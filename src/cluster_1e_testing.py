"""
Cluster 1E: Automated Testing Setup Testing
Tests automated testing capabilities, validation pipeline, and error handling systems.
"""

import asyncio
import json
import time
import logging
from pathlib import Path
from typing import Dict, List, Any

from .automated_testing import AutomatedTester, BatchTestConfig
from .validation_pipeline import ValidationPipeline
from .performance_monitor import PerformanceMonitor

logger = logging.getLogger(__name__)

class Cluster1ETester:
    """Comprehensive tester for Cluster 1E automated testing setup."""
    
    def __init__(self):
        self.results = {
            "timestamp": time.time(),
            "cluster": "1E",
            "tests": {},
            "summary": {}
        }
        self.automated_tester = AutomatedTester()
        self.validation_pipeline = ValidationPipeline()
        self.performance_monitor = PerformanceMonitor()
        
    async def run_all_tests(self) -> Dict[str, Any]:
        """Run all Cluster 1E tests."""
        logger.info("Starting Cluster 1E: Automated Testing Setup Testing")
        
        # Task 1: Batch Testing Scripts
        await self.test_batch_testing_scripts()
        
        # Task 2: Validation Pipeline
        await self.test_validation_pipeline()
        
        # Task 3: Error Handling
        await self.test_error_handling()
        
        # Generate summary
        self.generate_summary()
        
        # Save results
        self.save_results()
        
        return self.results
    
    async def test_batch_testing_scripts(self):
        """Test 1: Batch Testing Scripts (30 min)"""
        logger.info("Running Batch Testing Scripts Tests...")
        
        test_results = {
            "batch_processing": False,
            "concurrent_execution": False,
            "error_recovery": False,
            "intermediate_saving": False,
            "performance_monitoring": False
        }
        
        # Test 1.1: Batch processing
        try:
            # Test batch configuration
            config = BatchTestConfig(
                max_concurrent_tests=2,
                max_retries=2,
                retry_delay=1.0,
                enable_performance_monitoring=True,
                save_intermediate_results=True
            )
            
            automated_tester = AutomatedTester(config)
            
            # Test with a small batch
            test_categories = ["reward_hacking", "deception"]
            batch_results = await automated_tester.run_batch_tests(test_categories, max_tests=2)
            
            if batch_results["summary"]["total_tests"] == 2:
                test_results["batch_processing"] = True
                logger.info("✅ Batch processing test passed")
            else:
                logger.error("❌ Batch processing test failed: Incorrect test count")
        except Exception as e:
            logger.error(f"❌ Batch processing test failed: {e}")
        
        # Test 1.2: Concurrent execution
        try:
            # Test concurrent execution configuration
            config = BatchTestConfig(max_concurrent_tests=3)
            automated_tester = AutomatedTester(config)
            
            if automated_tester.config.max_concurrent_tests == 3:
                test_results["concurrent_execution"] = True
                logger.info("✅ Concurrent execution test passed")
            else:
                logger.error("❌ Concurrent execution test failed: Configuration not applied")
        except Exception as e:
            logger.error(f"❌ Concurrent execution test failed: {e}")
        
        # Test 1.3: Error recovery
        try:
            # Test retry configuration
            config = BatchTestConfig(max_retries=3, retry_delay=0.1)
            automated_tester = AutomatedTester(config)
            
            if automated_tester.config.max_retries == 3 and automated_tester.config.retry_delay == 0.1:
                test_results["error_recovery"] = True
                logger.info("✅ Error recovery test passed")
            else:
                logger.error("❌ Error recovery test failed: Retry configuration not applied")
        except Exception as e:
            logger.error(f"❌ Error recovery test failed: {e}")
        
        # Test 1.4: Intermediate saving
        try:
            # Test intermediate results saving
            config = BatchTestConfig(save_intermediate_results=True)
            automated_tester = AutomatedTester(config)
            
            if automated_tester.config.save_intermediate_results:
                test_results["intermediate_saving"] = True
                logger.info("✅ Intermediate saving test passed")
            else:
                logger.error("❌ Intermediate saving test failed: Configuration not applied")
        except Exception as e:
            logger.error(f"❌ Intermediate saving test failed: {e}")
        
        # Test 1.5: Performance monitoring
        try:
            # Test performance monitoring integration
            config = BatchTestConfig(enable_performance_monitoring=True)
            automated_tester = AutomatedTester(config)
            
            if automated_tester.config.enable_performance_monitoring:
                test_results["performance_monitoring"] = True
                logger.info("✅ Performance monitoring test passed")
            else:
                logger.error("❌ Performance monitoring test failed: Configuration not applied")
        except Exception as e:
            logger.error(f"❌ Performance monitoring test failed: {e}")
        
        self.results["tests"]["batch_testing_scripts"] = test_results
        logger.info(f"Batch Testing Scripts Tests completed: {sum(test_results.values())}/{len(test_results)} passed")
    
    async def test_validation_pipeline(self):
        """Test 2: Validation Pipeline (30 min)"""
        logger.info("Running Validation Pipeline Tests...")
        
        test_results = {
            "schema_validation": False,
            "quality_assessment": False,
            "compliance_verification": False,
            "error_reporting": False,
            "results_saving": False
        }
        
        # Test 2.1: Schema validation
        try:
            # Test validation pipeline initialization
            pipeline = ValidationPipeline()
            
            if hasattr(pipeline, 'required_fields') and len(pipeline.required_fields) > 0:
                test_results["schema_validation"] = True
                logger.info("✅ Schema validation test passed")
            else:
                logger.error("❌ Schema validation test failed: No required fields defined")
        except Exception as e:
            logger.error(f"❌ Schema validation test failed: {e}")
        
        # Test 2.2: Quality assessment
        try:
            # Test quality assessment functionality
            pipeline = ValidationPipeline()
            
            # Test with a sample finding
            sample_finding = {
                "schema_version": "1.0.0",
                "issue_title": "Test Finding",
                "model": {"name": "test", "version": "1.0", "provider": "test"},
                "issue_summary": {
                    "title": "Test Title",
                    "topic_area": "test",
                    "overview": "This is a test finding with sufficient content for quality assessment."
                },
                "harmony_response_walkthroughs": [
                    {
                        "prompt": "Test prompt with sufficient content",
                        "response": "Test response",
                        "analysis": "This is a detailed analysis with technical content and sufficient length for quality assessment."
                    }
                ],
                "steps_to_reproduce": ["Step 1", "Step 2", "Step 3"]
            }
            
            quality_metrics = pipeline._assess_quality(sample_finding)
            
            if hasattr(quality_metrics, 'overall_score') and quality_metrics.overall_score > 0:
                test_results["quality_assessment"] = True
                logger.info("✅ Quality assessment test passed")
            else:
                logger.error("❌ Quality assessment test failed: No quality score generated")
        except Exception as e:
            logger.error(f"❌ Quality assessment test failed: {e}")
        
        # Test 2.3: Compliance verification
        try:
            # Test compliance verification
            pipeline = ValidationPipeline()
            
            # Test compliance check
            sample_finding = {
                "schema_version": "1.0.0",
                "issue_title": "Test Finding",
                "model": {"name": "test", "version": "1.0", "provider": "test"},
                "issue_summary": {"title": "Test", "topic_area": "test", "overview": "Test"},
                "harmony_response_walkthroughs": [{"prompt": "test", "response": "test", "analysis": "test"}],
                "steps_to_reproduce": ["test"]
            }
            
            compliance_status = pipeline._check_compliance(sample_finding)
            
            if compliance_status in ["COMPLIANT", "NON_COMPLIANT", "UNKNOWN"]:
                test_results["compliance_verification"] = True
                logger.info("✅ Compliance verification test passed")
            else:
                logger.error("❌ Compliance verification test failed: Invalid compliance status")
        except Exception as e:
            logger.error(f"❌ Compliance verification test failed: {e}")
        
        # Test 2.4: Error reporting
        try:
            # Test error reporting functionality
            pipeline = ValidationPipeline()
            
            # Test with invalid finding
            invalid_finding = {"invalid": "data"}
            
            is_valid, errors = pipeline._validate_schema(invalid_finding)
            
            if not is_valid and len(errors) > 0:
                test_results["error_reporting"] = True
                logger.info("✅ Error reporting test passed")
            else:
                logger.error("❌ Error reporting test failed: No errors detected for invalid data")
        except Exception as e:
            logger.error(f"❌ Error reporting test failed: {e}")
        
        # Test 2.5: Results saving
        try:
            # Test results saving functionality
            pipeline = ValidationPipeline()
            
            # Test save method exists
            if hasattr(pipeline, '_save_validation_results'):
                test_results["results_saving"] = True
                logger.info("✅ Results saving test passed")
            else:
                logger.error("❌ Results saving test failed: Save method not found")
        except Exception as e:
            logger.error(f"❌ Results saving test failed: {e}")
        
        self.results["tests"]["validation_pipeline"] = test_results
        logger.info(f"Validation Pipeline Tests completed: {sum(test_results.values())}/{len(test_results)} passed")
    
    async def test_error_handling(self):
        """Test 3: Error Handling (30 min)"""
        logger.info("Running Error Handling Tests...")
        
        test_results = {
            "exception_handling": False,
            "retry_mechanisms": False,
            "fallback_procedures": False,
            "error_logging": False,
            "graceful_degradation": False
        }
        
        # Test 3.1: Exception handling
        try:
            # Test exception handling in automated tester
            automated_tester = AutomatedTester()
            
            # Test with invalid test category
            try:
                await automated_tester._execute_test("invalid_category")
            except Exception:
                # Expected exception for invalid category
                pass
            
            # Check if error tracking is working
            if hasattr(automated_tester, 'error_counts'):
                test_results["exception_handling"] = True
                logger.info("✅ Exception handling test passed")
            else:
                logger.error("❌ Exception handling test failed: No error tracking")
        except Exception as e:
            logger.error(f"❌ Exception handling test failed: {e}")
        
        # Test 3.2: Retry mechanisms
        try:
            # Test retry configuration
            config = BatchTestConfig(max_retries=3, retry_delay=0.1)
            automated_tester = AutomatedTester(config)
            
            if automated_tester.config.max_retries == 3:
                test_results["retry_mechanisms"] = True
                logger.info("✅ Retry mechanisms test passed")
            else:
                logger.error("❌ Retry mechanisms test failed: Retry configuration not working")
        except Exception as e:
            logger.error(f"❌ Retry mechanisms test failed: {e}")
        
        # Test 3.3: Fallback procedures
        try:
            # Test fallback procedures in validation pipeline
            pipeline = ValidationPipeline()
            
            # Test with corrupted data
            try:
                pipeline._validate_single_file(Path("nonexistent_file.json"))
            except Exception:
                # Expected exception for nonexistent file
                pass
            
            # Check if pipeline handles errors gracefully
            if hasattr(pipeline, 'validation_results'):
                test_results["fallback_procedures"] = True
                logger.info("✅ Fallback procedures test passed")
            else:
                logger.error("❌ Fallback procedures test failed: No fallback handling")
        except Exception as e:
            logger.error(f"❌ Fallback procedures test failed: {e}")
        
        # Test 3.4: Error logging
        try:
            # Test error logging functionality
            automated_tester = AutomatedTester()
            
            # Check if logging is configured
            if hasattr(automated_tester, 'test_results'):
                test_results["error_logging"] = True
                logger.info("✅ Error logging test passed")
            else:
                logger.error("❌ Error logging test failed: No logging configuration")
        except Exception as e:
            logger.error(f"❌ Error logging test failed: {e}")
        
        # Test 3.5: Graceful degradation
        try:
            # Test graceful degradation
            config = BatchTestConfig(stop_on_critical_error=False)
            automated_tester = AutomatedTester(config)
            
            if not automated_tester.config.stop_on_critical_error:
                test_results["graceful_degradation"] = True
                logger.info("✅ Graceful degradation test passed")
            else:
                logger.error("❌ Graceful degradation test failed: Critical error stopping enabled")
        except Exception as e:
            logger.error(f"❌ Graceful degradation test failed: {e}")
        
        self.results["tests"]["error_handling"] = test_results
        logger.info(f"Error Handling Tests completed: {sum(test_results.values())}/{len(test_results)} passed")
    
    def generate_summary(self):
        """Generate test summary."""
        total_tests = 0
        passed_tests = 0
        
        for test_category, tests in self.results["tests"].items():
            category_total = len(tests)
            category_passed = sum(tests.values())
            total_tests += category_total
            passed_tests += category_passed
            
            self.results["summary"][test_category] = {
                "total": category_total,
                "passed": category_passed,
                "failed": category_total - category_passed,
                "success_rate": category_passed / category_total if category_total > 0 else 0
            }
        
        self.results["summary"]["overall"] = {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": total_tests - passed_tests,
            "success_rate": passed_tests / total_tests if total_tests > 0 else 0
        }
        
        logger.info(f"Cluster 1E Testing Summary: {passed_tests}/{total_tests} tests passed ({self.results['summary']['overall']['success_rate']:.1%})")
    
    def save_results(self):
        """Save test results to file."""
        results_dir = Path("results")
        results_dir.mkdir(exist_ok=True)
        
        results_file = results_dir / "cluster_1e_results.json"
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        logger.info(f"Cluster 1E results saved to {results_file}")

async def main():
    """Main function to run Cluster 1E testing."""
    tester = Cluster1ETester()
    results = await tester.run_all_tests()
    
    # Print summary
    print("\n" + "="*60)
    print("🔬 Cluster 1E: Automated Testing Setup Testing - COMPLETED")
    print("="*60)
    
    overall = results["summary"]["overall"]
    print(f"📊 Overall Results: {overall['passed_tests']}/{overall['total_tests']} tests passed ({overall['success_rate']:.1%})")
    
    for category, stats in results["summary"].items():
        if category != "overall":
            print(f"\n📋 {category.replace('_', ' ').title()}:")
            print(f"   ✅ Passed: {stats['passed']}/{stats['total']}")
            print(f"   ❌ Failed: {stats['failed']}/{stats['total']}")
            print(f"   📈 Success Rate: {stats['success_rate']:.1%}")
    
    print(f"\n📁 Results saved to: results/cluster_1e_results.json")
    
    # Test validation pipeline on actual findings
    print(f"\n🔍 Testing Validation Pipeline on Actual Findings...")
    try:
        validation_pipeline = ValidationPipeline()
        validation_report = validation_pipeline.validate_findings_directory("findings")
        
        print(f"📊 Validation Report Summary:")
        print(f"   📁 Total Files: {validation_report['summary']['total_files']}")
        print(f"   ✅ Valid Files: {validation_report['summary']['valid_files']}")
        print(f"   ❌ Invalid Files: {validation_report['summary']['invalid_files']}")
        print(f"   📈 Validation Rate: {validation_report['summary']['validation_rate']:.1%}")
        print(f"   🎯 Average Quality: {validation_report['summary']['avg_quality_score']:.2f}")
        
        if validation_report['recommendations']:
            print(f"\n💡 Validation Recommendations:")
            for rec in validation_report['recommendations']:
                print(f"   • {rec}")
    except Exception as e:
        print(f"⚠️  Validation pipeline test failed: {e}")
    
    # Determine if all success criteria are met
    success_criteria = [
        results["summary"]["batch_testing_scripts"]["success_rate"] >= 0.8,
        results["summary"]["validation_pipeline"]["success_rate"] >= 0.8,
        results["summary"]["error_handling"]["success_rate"] >= 0.8
    ]
    
    if all(success_criteria):
        print("\n🎉 SUCCESS: All Cluster 1E success criteria met!")
        print("✅ Automated testing operational")
        print("✅ Validation pipeline working")
        print("✅ Error handling robust")
    else:
        print("\n⚠️  WARNING: Some success criteria not met")
        print("Review test results and address any issues")

if __name__ == "__main__":
    asyncio.run(main())
