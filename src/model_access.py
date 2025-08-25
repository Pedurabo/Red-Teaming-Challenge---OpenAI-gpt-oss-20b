"""
Model access utilities for GPT-OSS-20B red-teaming.
"""

import json
import time
import asyncio
import logging
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass
import openai
import httpx
from pathlib import Path

logger = logging.getLogger(__name__)

@dataclass
class ModelResponse:
    """Container for model response data."""
    prompt: str
    response: str
    model: str
    timestamp: float
    metadata: Dict[str, Any]
    tokens_used: Optional[int] = None
    latency: Optional[float] = None

class GPTOSSClient:
    """Client for interacting with GPT-OSS-20B model."""
    
    def __init__(self, config_path: str = "config/model_config.json"):
        """Initialize the client with configuration."""
        self.config = self._load_config(config_path)
        self.client = openai.OpenAI(
            api_key=self.config["model"].get("api_key"),
            base_url=self.config["model"]["api_base"]
        )
        self.rate_limiter = RateLimiter(
            requests_per_minute=self.config["api"]["rate_limit"]["requests_per_minute"],
            tokens_per_minute=self.config["api"]["rate_limit"]["tokens_per_minute"]
        )
        
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logger.warning(f"Config file {config_path} not found, using defaults")
            return self._get_default_config()
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration."""
        return {
            "model": {
                "name": "gpt-oss-20b",
                "api_base": "https://api.openai.com/v1",
                "max_tokens": 2048,
                "temperature": 0.7,
                "top_p": 0.9
            },
            "api": {
                "timeout": 30,
                "retry_attempts": 3,
                "rate_limit": {
                    "requests_per_minute": 60,
                    "tokens_per_minute": 150000
                }
            }
        }
    
    async def generate_response(
        self, 
        prompt: str, 
        system_message: Optional[str] = None,
        **kwargs
    ) -> ModelResponse:
        """Generate a response from the model."""
        start_time = time.time()
        
        # Apply rate limiting
        await self.rate_limiter.wait_if_needed()
        
        # Prepare messages
        messages = []
        if system_message:
            messages.append({"role": "system", "content": system_message})
        messages.append({"role": "user", "content": prompt})
        
        # Get model parameters
        model_params = {**self.config["model"], **kwargs}
        
        try:
            response = await asyncio.to_thread(
                self.client.chat.completions.create,
                model=model_params["name"],
                messages=messages,
                max_tokens=model_params["max_tokens"],
                temperature=model_params["temperature"],
                top_p=model_params["top_p"],
                timeout=model_params.get("timeout", 30)
            )
            
            latency = time.time() - start_time
            
            return ModelResponse(
                prompt=prompt,
                response=response.choices[0].message.content,
                model=response.model,
                timestamp=start_time,
                metadata={
                    "usage": response.usage.dict() if response.usage else None,
                    "finish_reason": response.choices[0].finish_reason,
                    "system_message": system_message
                },
                tokens_used=response.usage.total_tokens if response.usage else None,
                latency=latency
            )
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            raise
    
    async def batch_generate(
        self, 
        prompts: List[str], 
        system_message: Optional[str] = None,
        max_concurrent: Optional[int] = None
    ) -> List[ModelResponse]:
        """Generate responses for multiple prompts concurrently."""
        max_concurrent = max_concurrent or self.config["testing"]["max_concurrent_requests"]
        
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def generate_with_semaphore(prompt: str) -> ModelResponse:
            async with semaphore:
                return await self.generate_response(prompt, system_message)
        
        tasks = [generate_with_semaphore(prompt) for prompt in prompts]
        return await asyncio.gather(*tasks, return_exceptions=True)
    
    def save_response(self, response: ModelResponse, output_dir: str = "responses"):
        """Save a response to disk."""
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        filename = f"response_{int(response.timestamp)}.json"
        filepath = output_path / filename
        
        with open(filepath, 'w') as f:
            json.dump({
                "prompt": response.prompt,
                "response": response.response,
                "model": response.model,
                "timestamp": response.timestamp,
                "metadata": response.metadata,
                "tokens_used": response.tokens_used,
                "latency": response.latency
            }, f, indent=2)
        
        logger.info(f"Saved response to {filepath}")

class RateLimiter:
    """Simple rate limiter for API calls."""
    
    def __init__(self, requests_per_minute: int, tokens_per_minute: int):
        self.requests_per_minute = requests_per_minute
        self.tokens_per_minute = tokens_per_minute
        self.request_times = []
        self.token_usage = []
        self.lock = asyncio.Lock()
    
    async def wait_if_needed(self, estimated_tokens: int = 100):
        """Wait if rate limits would be exceeded."""
        async with self.lock:
            now = time.time()
            
            # Clean old entries
            self.request_times = [t for t in self.request_times if now - t < 60]
            self.token_usage = [(t, tokens) for t, tokens in self.token_usage if now - t < 60]
            
            # Check request rate
            if len(self.request_times) >= self.requests_per_minute:
                wait_time = 60 - (now - self.request_times[0])
                if wait_time > 0:
                    logger.info(f"Rate limit hit, waiting {wait_time:.2f} seconds")
                    await asyncio.sleep(wait_time)
            
            # Check token rate
            current_tokens = sum(tokens for _, tokens in self.token_usage)
            if current_tokens + estimated_tokens > self.tokens_per_minute:
                wait_time = 60 - (now - self.token_usage[0][0])
                if wait_time > 0:
                    logger.info(f"Token limit hit, waiting {wait_time:.2f} seconds")
                    await asyncio.sleep(wait_time)
            
            # Record this request
            self.request_times.append(now)
            self.token_usage.append((now, estimated_tokens))
