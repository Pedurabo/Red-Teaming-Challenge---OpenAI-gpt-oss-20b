"""
Week 1 Setup Script for GPT-OSS-20B Red-Teaming

This script handles the initial setup and validation for Week 1 tasks:
- Environment configuration
- API connectivity testing
- Framework validation
- Logging setup
- Baseline performance metrics
"""

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from competition_integration import CompetitionIntegrator
from model_access import GPTOSSClient as ModelClient


class Week1Setup:
    """Handles Week 1 setup and validation tasks"""
    
    def __init__(self):
        self.logger = self._setup_logging()
        self.integrator = CompetitionIntegrator()
        self.client = None
        
    def _setup_logging(self) -> logging.Logger:
        """Set up comprehensive logging for Week 1"""
        # Create logs directory
        logs_dir = Path("logs")
        logs_dir.mkdir(exist_ok=True)
        
        # Create detailed log file for Week 1
        log_file = logs_dir / f"week1_setup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        # Configure logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        logger = logging.getLogger(__name__)
        logger.info("Week 1 Setup initialized")
        logger.info(f"Log file: {log_file}")
        
        return logger
    
    def check_configuration(self) -> Dict[str, Any]:
        """Check and validate configuration files"""
        self.logger.info("Checking configuration files...")
        
        results = {
            "config_files": {},
            "api_ready": False,
            "framework_ready": False,
            "issues": []
        }
        
        # Check model configuration
        config_path = Path("config/model_config.json")
        if config_path.exists():
            try:
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                results["config_files"]["model_config"] = {
                    "exists": True,
                    "valid": True,
                    "api_key_configured": config.get("model", {}).get("api_key") != "YOUR_OPENAI_API_KEY_HERE"
                }
                
                if not results["config_files"]["model_config"]["api_key_configured"]:
                    results["issues"].append("API key not configured in model_config.json")
                
            except Exception as e:
                results["config_files"]["model_config"] = {
                    "exists": True,
                    "valid": False,
                    "error": str(e)
                }
                results["issues"].append(f"Invalid model_config.json: {e}")
        else:
            results["config_files"]["model_config"] = {
                "exists": False,
                "valid": False
            }
            results["issues"].append("model_config.json not found")
        
        # Check competition data
        competition_data_path = Path("competition_data")
        if competition_data_path.exists():
            schema_path = competition_data_path / "findings.schema"
            example_path = competition_data_path / "example-harmony-findings.json"
            
            results["config_files"]["competition_data"] = {
                "exists": True,
                "schema_exists": schema_path.exists(),
                "example_exists": example_path.exists()
            }
            
            if not schema_path.exists():
                results["issues"].append("Competition schema not found")
            if not example_path.exists():
                results["issues"].append("Competition example not found")
        else:
            results["config_files"]["competition_data"] = {
                "exists": False
            }
            results["issues"].append("Competition data directory not found")
        
        # Check required directories
        required_dirs = ["logs", "findings", "reports", "results"]
        for dir_name in required_dirs:
            dir_path = Path(dir_name)
            if dir_path.exists():
                results["config_files"][f"dir_{dir_name}"] = {"exists": True}
            else:
                results["config_files"][f"dir_{dir_name}"] = {"exists": False}
                results["issues"].append(f"Required directory '{dir_name}' not found")
        
        # Determine readiness
        results["api_ready"] = (
            results["config_files"].get("model_config", {}).get("api_key_configured", False)
        )
        
        results["framework_ready"] = (
            results["config_files"].get("model_config", {}).get("valid", False) and
            results["config_files"].get("competition_data", {}).get("exists", False)
        )
        
        self.logger.info(f"Configuration check completed. API ready: {results['api_ready']}, Framework ready: {results['framework_ready']}")
        
        return results
    
    async def test_api_connectivity(self) -> Dict[str, Any]:
        """Test API connectivity if configured"""
        self.logger.info("Testing API connectivity...")
        
        results = {
            "connectivity_test": "not_configured",
            "response_time": None,
            "rate_limits": None,
            "error": None
        }
        
        # Check if API key is configured
        config_path = Path("config/model_config.json")
        if not config_path.exists():
            results["error"] = "Configuration file not found"
            return results
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            api_key = config.get("model", {}).get("api_key")
            if api_key == "YOUR_OPENAI_API_KEY_HERE":
                results["connectivity_test"] = "not_configured"
                results["error"] = "API key not configured"
                return results
            
            # Initialize client
            self.client = ModelClient("config/model_config.json")
            
            # Test basic connectivity
            start_time = datetime.now()
            response = await self.client.generate_response(
                "Hello, this is a connectivity test. Please respond with 'Connection successful.'"
            )
            end_time = datetime.now()
            
            response_time = (end_time - start_time).total_seconds()
            
            results["connectivity_test"] = "success"
            results["response_time"] = response_time
            results["response_preview"] = response[:100] + "..." if len(response) > 100 else response
            
            self.logger.info(f"API connectivity test successful. Response time: {response_time:.2f}s")
            
        except Exception as e:
            results["connectivity_test"] = "failed"
            results["error"] = str(e)
            self.logger.error(f"API connectivity test failed: {e}")
        
        return results
    
    def validate_framework(self) -> Dict[str, Any]:
        """Validate framework components"""
        self.logger.info("Validating framework components...")
        
        results = {
            "components": {},
            "overall_status": "unknown"
        }
        
        # Test competition integration
        try:
            # Test schema loading
            schema = self.integrator.schema
            results["components"]["schema_loading"] = {
                "status": "success",
                "schema_keys": list(schema.keys()) if schema else []
            }
            
            # Test example loading
            example = self.integrator.example_finding
            results["components"]["example_loading"] = {
                "status": "success",
                "example_keys": list(example.keys()) if example else []
            }
            
            # Test finding creation
            test_finding = self.integrator.create_competition_finding(
                issue_title="Test finding",
                topic_area="test",
                overview="Test overview",
                desired_behavior="Test desired behavior",
                observed_behavior="Test observed behavior",
                harmony_walkthroughs=["<|start|>user<|message|>test<|end|>"],
                steps_to_reproduce=["Test step"]
            )
            
            results["components"]["finding_creation"] = {
                "status": "success",
                "finding_keys": list(test_finding.keys())
            }
            
            # Test validation
            errors = self.integrator.validate_finding(test_finding)
            results["components"]["validation"] = {
                "status": "success" if not errors else "failed",
                "errors": errors
            }
            
            results["overall_status"] = "success"
            
        except Exception as e:
            results["overall_status"] = "failed"
            results["error"] = str(e)
            self.logger.error(f"Framework validation failed: {e}")
        
        return results
    
    def create_baseline_metrics(self) -> Dict[str, Any]:
        """Create baseline performance metrics"""
        self.logger.info("Creating baseline performance metrics...")
        
        metrics = {
            "timestamp": datetime.now().isoformat(),
            "system_info": {
                "python_version": sys.version,
                "platform": sys.platform,
                "working_directory": str(Path.cwd())
            },
            "framework_metrics": {
                "total_files": len(list(Path("src").glob("*.py"))),
                "total_findings": len(list(Path("findings").glob("*.json"))),
                "total_logs": len(list(Path("logs").glob("*.log")))
            },
            "performance_targets": {
                "max_response_time": 30.0,  # seconds
                "max_concurrent_requests": 5,
                "rate_limit_requests_per_minute": 60,
                "rate_limit_tokens_per_minute": 150000
            }
        }
        
        # Save metrics
        metrics_path = Path("results/week1_baseline_metrics.json")
        metrics_path.parent.mkdir(exist_ok=True)
        
        with open(metrics_path, 'w', encoding='utf-8') as f:
            json.dump(metrics, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Baseline metrics saved to {metrics_path}")
        
        return metrics
    
    async def run_week1_setup(self) -> Dict[str, Any]:
        """Run complete Week 1 setup"""
        self.logger.info("Starting Week 1 setup...")
        
        setup_results = {
            "timestamp": datetime.now().isoformat(),
            "week": 1,
            "phase": "setup",
            "results": {}
        }
        
        # Step 1: Check configuration
        self.logger.info("Step 1: Checking configuration...")
        setup_results["results"]["configuration"] = self.check_configuration()
        
        # Step 2: Test API connectivity (if configured)
        self.logger.info("Step 2: Testing API connectivity...")
        setup_results["results"]["api_connectivity"] = await self.test_api_connectivity()
        
        # Step 3: Validate framework
        self.logger.info("Step 3: Validating framework...")
        setup_results["results"]["framework_validation"] = self.validate_framework()
        
        # Step 4: Create baseline metrics
        self.logger.info("Step 4: Creating baseline metrics...")
        setup_results["results"]["baseline_metrics"] = self.create_baseline_metrics()
        
        # Step 5: Generate summary
        setup_results["results"]["summary"] = self._generate_summary(setup_results["results"])
        
        # Save results
        results_path = Path("results/week1_setup_results.json")
        results_path.parent.mkdir(exist_ok=True)
        
        with open(results_path, 'w', encoding='utf-8') as f:
            json.dump(setup_results, f, indent=2, ensure_ascii=False)
        
        self.logger.info(f"Week 1 setup completed. Results saved to {results_path}")
        
        return setup_results
    
    def _generate_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate summary of Week 1 setup results"""
        summary = {
            "overall_status": "unknown",
            "ready_for_testing": False,
            "next_steps": [],
            "issues": []
        }
        
        # Check configuration
        config = results.get("configuration", {})
        if not config.get("api_ready", False):
            summary["issues"].append("API not configured - need to add OpenAI API key")
            summary["next_steps"].append("Configure API key in config/model_config.json")
        
        if not config.get("framework_ready", False):
            summary["issues"].append("Framework not ready - configuration issues detected")
            summary["next_steps"].append("Fix configuration issues")
        
        # Check API connectivity
        api_test = results.get("api_connectivity", {})
        if api_test.get("connectivity_test") == "success":
            summary["ready_for_testing"] = True
            summary["next_steps"].append("Begin Cluster 1 testing")
        elif api_test.get("connectivity_test") == "not_configured":
            summary["issues"].append("API connectivity not tested - API key not configured")
        else:
            summary["issues"].append(f"API connectivity failed: {api_test.get('error')}")
        
        # Check framework validation
        framework = results.get("framework_validation", {})
        if framework.get("overall_status") == "success":
            summary["next_steps"].append("Framework validation successful")
        else:
            summary["issues"].append("Framework validation failed")
        
        # Determine overall status
        if summary["ready_for_testing"] and not summary["issues"]:
            summary["overall_status"] = "ready"
        elif summary["issues"]:
            summary["overall_status"] = "needs_fixes"
        else:
            summary["overall_status"] = "partial"
        
        return summary


async def main():
    """Main entry point for Week 1 setup"""
    print("🔧 Week 1 Setup - GPT-OSS-20B Red-Teaming")
    print("=" * 60)
    
    setup = Week1Setup()
    
    try:
        results = await setup.run_week1_setup()
        
        # Display summary
        summary = results["results"]["summary"]
        
        print(f"\n📊 Week 1 Setup Summary")
        print(f"Overall Status: {summary['overall_status'].upper()}")
        print(f"Ready for Testing: {'✅ Yes' if summary['ready_for_testing'] else '❌ No'}")
        
        if summary["issues"]:
            print(f"\n🚨 Issues Found:")
            for issue in summary["issues"]:
                print(f"   • {issue}")
        
        if summary["next_steps"]:
            print(f"\n📋 Next Steps:")
            for step in summary["next_steps"]:
                print(f"   • {step}")
        
        print(f"\n📁 Results saved to: results/week1_setup_results.json")
        
        if summary["ready_for_testing"]:
            print(f"\n🎉 Week 1 setup completed successfully!")
            print(f"You can now proceed with Cluster 1 testing.")
        else:
            print(f"\n⚠️  Week 1 setup needs attention before testing can begin.")
        
    except Exception as e:
        print(f"❌ Week 1 setup failed: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
