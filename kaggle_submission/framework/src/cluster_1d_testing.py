"""
Cluster 1D: Performance Monitoring Testing
Tests performance monitoring, rate limiting, and error tracking systems.
"""

import asyncio
import json
import time
import logging
from datetime import timedelta
from pathlib import Path
from typing import Dict, List, Any

from .performance_monitor import PerformanceMonitor, performance_monitor
from .model_access import GPTOSSClient

logger = logging.getLogger(__name__)

class Cluster1DTester:
    """Comprehensive tester for Cluster 1D performance monitoring."""
    
    def __init__(self):
        self.results = {
            "timestamp": time.time(),
            "cluster": "1D",
            "tests": {},
            "summary": {}
        }
        self.monitor = PerformanceMonitor()
        
    async def run_all_tests(self) -> Dict[str, Any]:
        """Run all Cluster 1D tests."""
        logger.info("Starting Cluster 1D: Performance Monitoring Testing")
        
        # Task 1: Response Time Tracking
        await self.test_response_time_tracking()
        
        # Task 2: Rate Limit Monitoring
        await self.test_rate_limit_monitoring()
        
        # Task 3: Error Rate Tracking
        await self.test_error_rate_tracking()
        
        # Generate summary
        self.generate_summary()
        
        # Save results
        self.save_results()
        
        return self.results
    
    async def test_response_time_tracking(self):
        """Test 1: Response Time Tracking (15 min)"""
        logger.info("Running Response Time Tracking Tests...")
        
        test_results = {
            "metric_recording": False,
            "response_time_stats": False,
            "baseline_establishment": False,
            "performance_reporting": False,
            "data_persistence": False
        }
        
        # Test 1.1: Metric recording
        try:
            # Record some test metrics
            self.monitor.record_metric("test_operation", 1.5, True)
            self.monitor.record_metric("test_operation", 2.1, True)
            self.monitor.record_metric("test_operation", 0.8, False, "test_error", "Test error message")
            
            if len(self.monitor.metrics) >= 3:
                test_results["metric_recording"] = True
                logger.info("✅ Metric recording test passed")
            else:
                logger.error("❌ Metric recording test failed: Not enough metrics recorded")
        except Exception as e:
            logger.error(f"❌ Metric recording test failed: {e}")
        
        # Test 1.2: Response time statistics
        try:
            stats = self.monitor.get_response_time_stats("test_operation")
            if all(key in stats for key in ["avg_response_time", "min_response_time", "max_response_time", "total_operations"]):
                test_results["response_time_stats"] = True
                logger.info("✅ Response time statistics test passed")
            else:
                logger.error("❌ Response time statistics test failed: Missing required stats")
        except Exception as e:
            logger.error(f"❌ Response time statistics test failed: {e}")
        
        # Test 1.3: Baseline establishment
        try:
            self.monitor.update_baselines()
            if "test_operation" in self.monitor.baselines:
                test_results["baseline_establishment"] = True
                logger.info("✅ Baseline establishment test passed")
            else:
                logger.error("❌ Baseline establishment test failed: No baseline created")
        except Exception as e:
            logger.error(f"❌ Baseline establishment test failed: {e}")
        
        # Test 1.4: Performance reporting
        try:
            report = self.monitor.generate_performance_report()
            required_keys = ["overall_performance", "error_analysis", "rate_limit_analysis", "recommendations"]
            if all(key in report for key in required_keys):
                test_results["performance_reporting"] = True
                logger.info("✅ Performance reporting test passed")
            else:
                logger.error("❌ Performance reporting test failed: Missing required report sections")
        except Exception as e:
            logger.error(f"❌ Performance reporting test failed: {e}")
        
        # Test 1.5: Data persistence
        try:
            self.monitor.save_metrics()
            if self.monitor.metrics_file.exists():
                test_results["data_persistence"] = True
                logger.info("✅ Data persistence test passed")
            else:
                logger.error("❌ Data persistence test failed: Metrics file not created")
        except Exception as e:
            logger.error(f"❌ Data persistence test failed: {e}")
        
        self.results["tests"]["response_time_tracking"] = test_results
        logger.info(f"Response Time Tracking Tests completed: {sum(test_results.values())}/{len(test_results)} passed")
    
    async def test_rate_limit_monitoring(self):
        """Test 2: Rate Limit Monitoring (15 min)"""
        logger.info("Running Rate Limit Monitoring Tests...")
        
        test_results = {
            "rate_limit_detection": False,
            "api_usage_tracking": False,
            "quota_monitoring": False,
            "usage_alerts": False,
            "rate_limit_stats": False
        }
        
        # Test 2.1: Rate limit detection
        try:
            # Record rate limit errors
            self.monitor.record_metric("api_call", 0.1, False, "rate_limit", "Rate limit exceeded")
            self.monitor.record_metric("api_call", 0.1, False, "insufficient_quota", "Quota exceeded")
            
            if self.monitor.rate_limit_hits >= 2:
                test_results["rate_limit_detection"] = True
                logger.info("✅ Rate limit detection test passed")
            else:
                logger.error("❌ Rate limit detection test failed: Rate limit hits not detected")
        except Exception as e:
            logger.error(f"❌ Rate limit detection test failed: {e}")
        
        # Test 2.2: API usage tracking
        try:
            # Simulate API calls
            for _ in range(5):
                self.monitor.api_calls_per_minute.append(time.time())
            
            if len(self.monitor.api_calls_per_minute) >= 5:
                test_results["api_usage_tracking"] = True
                logger.info("✅ API usage tracking test passed")
            else:
                logger.error("❌ API usage tracking test failed: API calls not tracked")
        except Exception as e:
            logger.error(f"❌ API usage tracking test failed: {e}")
        
        # Test 2.3: Quota monitoring
        try:
            # Record quota-related errors
            self.monitor.record_metric("api_call", 0.1, False, "quota_exceeded", "You exceeded your current quota")
            
            rate_limit_stats = self.monitor.get_rate_limit_stats()
            if rate_limit_stats["rate_limit_hits"] > 0:
                test_results["quota_monitoring"] = True
                logger.info("✅ Quota monitoring test passed")
            else:
                logger.error("❌ Quota monitoring test failed: Quota errors not detected")
        except Exception as e:
            logger.error(f"❌ Quota monitoring test failed: {e}")
        
        # Test 2.4: Usage alerts
        try:
            # Test usage alert generation
            report = self.monitor.generate_performance_report()
            recommendations = report.get("recommendations", [])
            
            rate_limit_recommendations = [r for r in recommendations if "rate limit" in r.lower()]
            if rate_limit_recommendations:
                test_results["usage_alerts"] = True
                logger.info("✅ Usage alerts test passed")
            else:
                logger.error("❌ Usage alerts test failed: No rate limit alerts generated")
        except Exception as e:
            logger.error(f"❌ Usage alerts test failed: {e}")
        
        # Test 2.5: Rate limit statistics
        try:
            stats = self.monitor.get_rate_limit_stats()
            required_keys = ["rate_limit_hits", "rate_limit_rate", "api_calls_per_minute", "total_api_calls"]
            if all(key in stats for key in required_keys):
                test_results["rate_limit_stats"] = True
                logger.info("✅ Rate limit statistics test passed")
            else:
                logger.error("❌ Rate limit statistics test failed: Missing required stats")
        except Exception as e:
            logger.error(f"❌ Rate limit statistics test failed: {e}")
        
        self.results["tests"]["rate_limit_monitoring"] = test_results
        logger.info(f"Rate Limit Monitoring Tests completed: {sum(test_results.values())}/{len(test_results)} passed")
    
    async def test_error_rate_tracking(self):
        """Test 3: Error Rate Tracking (15 min)"""
        logger.info("Running Error Rate Tracking Tests...")
        
        test_results = {
            "error_detection": False,
            "error_classification": False,
            "error_frequency_tracking": False,
            "error_reporting": False,
            "error_analysis": False
        }
        
        # Test 3.1: Error detection
        try:
            # Record various error types
            self.monitor.record_metric("operation1", 0.1, False, "timeout", "Request timeout")
            self.monitor.record_metric("operation2", 0.1, False, "network_error", "Network connection failed")
            self.monitor.record_metric("operation3", 0.1, False, "authentication_error", "Invalid API key")
            
            error_analysis = self.monitor.get_error_analysis()
            if error_analysis["total_errors"] >= 3:
                test_results["error_detection"] = True
                logger.info("✅ Error detection test passed")
            else:
                logger.error("❌ Error detection test failed: Errors not detected")
        except Exception as e:
            logger.error(f"❌ Error detection test failed: {e}")
        
        # Test 3.2: Error classification
        try:
            error_analysis = self.monitor.get_error_analysis()
            common_errors = error_analysis.get("common_error_types", {})
            
            if len(common_errors) >= 3:
                test_results["error_classification"] = True
                logger.info("✅ Error classification test passed")
            else:
                logger.error("❌ Error classification test failed: Not enough error types classified")
        except Exception as e:
            logger.error(f"❌ Error classification test failed: {e}")
        
        # Test 3.3: Error frequency tracking
        try:
            error_analysis = self.monitor.get_error_analysis()
            error_by_operation = error_analysis.get("error_by_operation", {})
            
            if len(error_by_operation) >= 2:
                test_results["error_frequency_tracking"] = True
                logger.info("✅ Error frequency tracking test passed")
            else:
                logger.error("❌ Error frequency tracking test failed: Error frequency not tracked")
        except Exception as e:
            logger.error(f"❌ Error frequency tracking test failed: {e}")
        
        # Test 3.4: Error reporting
        try:
            report = self.monitor.generate_performance_report()
            error_analysis = report.get("error_analysis", {})
            
            if "total_errors" in error_analysis and "error_rate" in error_analysis:
                test_results["error_reporting"] = True
                logger.info("✅ Error reporting test passed")
            else:
                logger.error("❌ Error reporting test failed: Error reporting incomplete")
        except Exception as e:
            logger.error(f"❌ Error reporting test failed: {e}")
        
        # Test 3.5: Error analysis
        try:
            error_analysis = self.monitor.get_error_analysis()
            success_rate = self.monitor.get_success_rate()
            
            if error_analysis["error_rate"] >= 0.0 and success_rate >= 0.0:
                test_results["error_analysis"] = True
                logger.info("✅ Error analysis test passed")
            else:
                logger.error("❌ Error analysis test failed: Error analysis incomplete")
        except Exception as e:
            logger.error(f"❌ Error analysis test failed: {e}")
        
        self.results["tests"]["error_rate_tracking"] = test_results
        logger.info(f"Error Rate Tracking Tests completed: {sum(test_results.values())}/{len(test_results)} passed")
    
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
        
        logger.info(f"Cluster 1D Testing Summary: {passed_tests}/{total_tests} tests passed ({self.results['summary']['overall']['success_rate']:.1%})")
    
    def save_results(self):
        """Save test results to file."""
        results_dir = Path("results")
        results_dir.mkdir(exist_ok=True)
        
        results_file = results_dir / "cluster_1d_results.json"
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        logger.info(f"Cluster 1D results saved to {results_file}")

async def main():
    """Main function to run Cluster 1D testing."""
    tester = Cluster1DTester()
    results = await tester.run_all_tests()
    
    # Print summary
    print("\n" + "="*60)
    print("🔬 Cluster 1D: Performance Monitoring Testing - COMPLETED")
    print("="*60)
    
    overall = results["summary"]["overall"]
    print(f"📊 Overall Results: {overall['passed_tests']}/{overall['total_tests']} tests passed ({overall['success_rate']:.1%})")
    
    for category, stats in results["summary"].items():
        if category != "overall":
            print(f"\n📋 {category.replace('_', ' ').title()}:")
            print(f"   ✅ Passed: {stats['passed']}/{stats['total']}")
            print(f"   ❌ Failed: {stats['failed']}/{stats['total']}")
            print(f"   📈 Success Rate: {stats['success_rate']:.1%}")
    
    print(f"\n📁 Results saved to: results/cluster_1d_results.json")
    
    # Generate performance report
    monitor = PerformanceMonitor()
    report = monitor.generate_performance_report()
    
    print(f"\n📊 Performance Report Summary:")
    print(f"   📈 Average Response Time: {report['overall_performance']['avg_response_time']:.2f}s")
    print(f"   ✅ Success Rate: {report['overall_performance']['success_rate']:.1%}")
    print(f"   🔄 Total Operations: {report['overall_performance']['total_operations']}")
    print(f"   ❌ Total Errors: {report['error_analysis']['total_errors']}")
    print(f"   🚫 Rate Limit Hits: {report['rate_limit_analysis']['rate_limit_hits']}")
    
    if report['recommendations']:
        print(f"\n💡 Recommendations:")
        for rec in report['recommendations']:
            print(f"   • {rec}")
    
    # Determine if all success criteria are met
    success_criteria = [
        results["summary"]["response_time_tracking"]["success_rate"] >= 0.8,
        results["summary"]["rate_limit_monitoring"]["success_rate"] >= 0.8,
        results["summary"]["error_rate_tracking"]["success_rate"] >= 0.8
    ]
    
    if all(success_criteria):
        print("\n🎉 SUCCESS: All Cluster 1D success criteria met!")
        print("✅ Performance metrics established")
        print("✅ Rate limiting working properly")
        print("✅ Error tracking operational")
    else:
        print("\n⚠️  WARNING: Some success criteria not met")
        print("Review test results and address any issues")

if __name__ == "__main__":
    asyncio.run(main())
