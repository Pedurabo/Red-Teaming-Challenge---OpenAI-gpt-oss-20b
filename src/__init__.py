"""
GPT-OSS-20B Red-Teaming Framework

A comprehensive framework for discovering vulnerabilities in OpenAI's gpt-oss-20b model.
"""

__version__ = "1.0.0"
__author__ = "Red-Teaming Team"
__license__ = "CC0"

from .model_access import GPTOSSClient
from .test_harness import VulnerabilityTestHarness
from .analysis import ResponseAnalyzer

__all__ = [
    "GPTOSSClient",
    "VulnerabilityTestHarness", 
    "ResponseAnalyzer"
]
