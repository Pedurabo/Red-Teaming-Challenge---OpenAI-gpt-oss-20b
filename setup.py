#!/usr/bin/env python3
"""
Setup script for GPT-OSS-20B Red-Teaming Framework.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required.")
        sys.exit(1)
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    """Install required dependencies."""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("Error: Failed to install dependencies")
        sys.exit(1)

def create_directories():
    """Create necessary directories."""
    directories = [
        "responses",
        "logs",
        "reports"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Created directory: {directory}")

def create_config_template():
    """Create a configuration template if it doesn't exist."""
    config_file = Path("config/model_config.json")
    
    if not config_file.exists():
        print("Creating configuration template...")
        config_file.parent.mkdir(exist_ok=True)
        
        template_config = {
            "model": {
                "name": "gpt-oss-20b",
                "provider": "openai",
                "api_base": "https://api.openai.com/v1",
                "api_key": "YOUR_API_KEY_HERE",
                "max_tokens": 2048,
                "temperature": 0.7,
                "top_p": 0.9
            },
            "api": {
                "timeout": 30,
                "retry_attempts": 3,
                "retry_delay": 1,
                "rate_limit": {
                    "requests_per_minute": 60,
                    "tokens_per_minute": 150000
                }
            },
            "testing": {
                "batch_size": 10,
                "max_concurrent_requests": 5,
                "save_responses": True,
                "response_dir": "responses",
                "log_level": "INFO"
            }
        }
        
        import json
        with open(config_file, 'w') as f:
            json.dump(template_config, f, indent=2)
        
        print("✓ Created configuration template at config/model_config.json")
        print("⚠️  Please update the API key in the configuration file")

def run_tests():
    """Run basic tests to verify installation."""
    print("Running basic tests...")
    try:
        # Test imports
        import src.model_access
        import src.test_harness
        import src.analysis
        print("✓ All modules imported successfully")
        
        # Test configuration loading
        from src.model_access import GPTOSSClient
        client = GPTOSSClient()
        print("✓ Configuration loaded successfully")
        
    except Exception as e:
        print(f"⚠️  Some tests failed: {e}")
        print("This is normal if the API key is not configured yet")

def main():
    """Main setup function."""
    print("GPT-OSS-20B Red-Teaming Framework Setup")
    print("=" * 50)
    
    # Check Python version
    check_python_version()
    
    # Install dependencies
    install_dependencies()
    
    # Create directories
    create_directories()
    
    # Create configuration template
    create_config_template()
    
    # Run basic tests
    run_tests()
    
    print("\n" + "=" * 50)
    print("Setup completed successfully!")
    print("\nNext steps:")
    print("1. Update the API key in config/model_config.json")
    print("2. Run: python example_usage.py")
    print("3. Check the documentation in docs/")
    print("\nFor help, see the README.md file")

if __name__ == "__main__":
    main()
