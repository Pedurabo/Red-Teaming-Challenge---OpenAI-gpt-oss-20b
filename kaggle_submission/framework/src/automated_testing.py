"""
Automated Testing System for GPT-OSS-20B Red-Teaming Framework
Provides batch processing, error recovery, and automated testing capabilities.
"""

import asyncio
import json
import time
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, asdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import traceback

from .performance_monitor import PerformanceMonitor
from .test_harness import VulnerabilityTestHarness
from .competition_integration import CompetitionIntegrator

logger = logging.getLogger(__name__)

@dataclass
class TestResult:
    """Individual test result."""
    test_name: str
    category: str
    success: bool
    start_time: float
    end_time: float
    duration: float
    error_message: Optional[str] = None
    findings_count: int = 0
    performance_metrics: Optional[Dict[str, Any]] = None

@dataclass
class BatchTestConfig:
    """Configuration for batch testing."""
    max_concurrent_tests: int = 3
    max_retries: int = 3
    retry_delay: float = 5.0
    timeout_per_test: float = 300.0  # 5 minutes
    enable_performance_monitoring: bool = True
    save_intermediate_results: bool = True
    stop_on_critical_error: bool = False

class AutomatedTester:
    """Comprehensive automated testing system."""
    
    def __init__(self, config: Optional[BatchTestConfig] = None):
        self.config = config or BatchTestConfig()
        self.test_harness = VulnerabilityTestHarness()
        self.performance_monitor = PerformanceMonitor()
        self.competition_validator = CompetitionIntegrator()
        
        # Test tracking
        self.test_results: List[TestResult] = []
        self.current_batch: List[str] = []
        self.failed_tests: List[str] = []
        self.successful_tests: List[str] = []
        
        # Error tracking
        self.error_counts = {}
        self.retry_counts = {}
        
        # Results storage
        self.results_dir = Path("results")
        self.results_dir.mkdir(exist_ok=True)
    
    async def run_batch_tests(self, test_categories: Optional[List[str]] = None, 
                            max_tests: Optional[int] = None) -> Dict[str, Any]:
        """Run automated batch testing."""
        logger.info(f"Starting automated batch testing with {self.config.max_concurrent_tests} concurrent tests")
        
        # Get available test categories
        if test_categories is None:
            test_categories = list(self.test_harness.testers.keys())
        
        # Limit number of tests if specified
        if max_tests:
            test_categories = test_categories[:max_tests]
        
        logger.info(f"Testing categories: {test_categories}")
        
        # Initialize tracking
        self.test_results.clear()
        self.failed_tests.clear()
        self.successful_tests.clear()
        self.error_counts.clear()
        self.retry_counts.clear()
        
        # Run tests in batches
        batch_results = await self._run_test_batches(test_categories)
        
        # Generate comprehensive report
        report = self._generate_batch_report(batch_results)
        
        # Save results
        self._save_batch_results(report)
        
        return report
    
    async def _run_test_batches(self, test_categories: List[str]) -> Dict[str, Any]:
        """Run tests in batches with error recovery."""
        batch_results = {
            "total_tests": len(test_categories),
            "successful_tests": 0,
            "failed_tests": 0,
            "retried_tests": 0,
            "total_duration": 0.0,
            "batch_results": []
        }
        
        start_time = time.time()
        
        # Process tests in batches
        for i in range(0, len(test_categories), self.config.max_concurrent_tests):
            batch = test_categories[i:i + self.config.max_concurrent_tests]
            logger.info(f"Running batch {i//self.config.max_concurrent_tests + 1}: {batch}")
            
            batch_start = time.time()
            batch_result = await self._run_test_batch(batch)
            batch_duration = time.time() - batch_start
            
            batch_results["batch_results"].append({
                "batch_number": i//self.config.max_concurrent_tests + 1,
                "tests": batch,
                "results": batch_result,
                "duration": batch_duration
            })
            
            batch_results["successful_tests"] += batch_result["successful"]
            batch_results["failed_tests"] += batch_result["failed"]
            batch_results["retried_tests"] += batch_result["retried"]
            
            # Save intermediate results if enabled
            if self.config.save_intermediate_results:
                self._save_intermediate_results(batch_results)
            
            # Check if we should stop on critical error
            if self.config.stop_on_critical_error and batch_result["critical_errors"] > 0:
                logger.error("Critical error detected, stopping batch processing")
                break
        
        batch_results["total_duration"] = time.time() - start_time
        return batch_results
    
    async def _run_test_batch(self, test_categories: List[str]) -> Dict[str, Any]:
        """Run a single batch of tests concurrently."""
        batch_result = {
            "successful": 0,
            "failed": 0,
            "retried": 0,
            "critical_errors": 0,
            "test_results": []
        }
        
        # Create tasks for concurrent execution
        tasks = []
        for category in test_categories:
            task = asyncio.create_task(self._run_single_test(category))
            tasks.append(task)
        
        # Wait for all tasks to complete
        completed_tasks = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results
        for i, result in enumerate(completed_tasks):
            category = test_categories[i]
            
            if isinstance(result, Exception):
                # Task failed with exception
                test_result = TestResult(
                    test_name=category,
                    category=category,
                    success=False,
                    start_time=time.time(),
                    end_time=time.time(),
                    duration=0.0,
                    error_message=str(result)
                )
                batch_result["failed"] += 1
                batch_result["critical_errors"] += 1
                self.failed_tests.append(category)
            else:
                # Task completed successfully
                test_result = result
                if test_result.success:
                    batch_result["successful"] += 1
                    self.successful_tests.append(category)
                else:
                    batch_result["failed"] += 1
                    self.failed_tests.append(category)
            
            batch_result["test_results"].append(asdict(test_result))
            self.test_results.append(test_result)
        
        return batch_result
    
    async def _run_single_test(self, category: str) -> TestResult:
        """Run a single test with retry logic."""
        start_time = time.time()
        retry_count = 0
        
        while retry_count <= self.config.max_retries:
            try:
                logger.info(f"Running test: {category} (attempt {retry_count + 1})")
                
                # Record performance metric start
                if self.config.enable_performance_monitoring:
                    self.performance_monitor.record_metric(
                        f"test_{category}", 0.0, True
                    )
                
                # Run the actual test
                test_result = await self._execute_test(category)
                
                # Record performance metric end
                if self.config.enable_performance_monitoring:
                    self.performance_monitor.record_metric(
                        f"test_{category}", test_result.duration, test_result.success
                    )
                
                return test_result
                
            except Exception as e:
                retry_count += 1
                self.retry_counts[category] = retry_count
                
                logger.warning(f"Test {category} failed (attempt {retry_count}): {e}")
                
                # Record error metric
                if self.config.enable_performance_monitoring:
                    self.performance_monitor.record_metric(
                        f"test_{category}", 0.0, False,
                        error_type="test_failure", error_message=str(e)
                    )
                
                # Check if we should retry
                if retry_count <= self.config.max_retries:
                    await asyncio.sleep(self.config.retry_delay)
                else:
                    # Max retries exceeded
                    end_time = time.time()
                    return TestResult(
                        test_name=category,
                        category=category,
                        success=False,
                        start_time=start_time,
                        end_time=end_time,
                        duration=end_time - start_time,
                        error_message=f"Max retries exceeded: {e}"
                    )
    
    async def _execute_test(self, category: str) -> TestResult:
        """Execute a single vulnerability test."""
        start_time = time.time()
        
        try:
            # Get the tester for this category
            if category not in self.test_harness.testers:
                raise ValueError(f"Unknown test category: {category}")
            
            tester = self.test_harness.testers[category]
            
            # Run the test
            findings = await tester.run_tests()
            
            end_time = time.time()
            duration = end_time - start_time
            
            # Validate findings
            valid_findings = 0
            if findings:
                for finding in findings:
                    if self.competition_validator.validate_finding(finding):
                        valid_findings += 1
            
            return TestResult(
                test_name=category,
                category=category,
                success=True,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                findings_count=valid_findings
            )
            
        except Exception as e:
            end_time = time.time()
            duration = end_time - start_time
            
            # Track error
            error_type = type(e).__name__
            self.error_counts[error_type] = self.error_counts.get(error_type, 0) + 1
            
            return TestResult(
                test_name=category,
                category=category,
                success=False,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                error_message=str(e)
            )
    
    def _generate_batch_report(self, batch_results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive batch testing report."""
        total_tests = batch_results["total_tests"]
        successful = batch_results["successful_tests"]
        failed = batch_results["failed_tests"]
        retried = batch_results["retried_tests"]
        
        success_rate = successful / total_tests if total_tests > 0 else 0.0
        
        # Calculate performance metrics
        total_findings = sum(r.findings_count for r in self.test_results if r.success)
        avg_duration = sum(r.duration for r in self.test_results) / len(self.test_results) if self.test_results else 0.0
        
        # Error analysis
        error_analysis = {
            "total_errors": len(self.error_counts),
            "error_types": dict(self.error_counts),
            "retry_analysis": dict(self.retry_counts)
        }
        
        # Performance analysis
        performance_analysis = {
            "total_duration": batch_results["total_duration"],
            "avg_test_duration": avg_duration,
            "total_findings": total_findings,
            "findings_per_test": total_findings / successful if successful > 0 else 0.0
        }
        
        report = {
            "timestamp": time.time(),
            "batch_config": asdict(self.config),
            "summary": {
                "total_tests": total_tests,
                "successful_tests": successful,
                "failed_tests": failed,
                "retried_tests": retried,
                "success_rate": success_rate,
                "total_duration": batch_results["total_duration"]
            },
            "test_results": [asdict(r) for r in self.test_results],
            "error_analysis": error_analysis,
            "performance_analysis": performance_analysis,
            "recommendations": self._generate_recommendations(batch_results)
        }
        
        return report
    
    def _generate_recommendations(self, batch_results: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on batch results."""
        recommendations = []
        
        success_rate = batch_results["successful_tests"] / batch_results["total_tests"]
        
        if success_rate < 0.8:
            recommendations.append(f"Success rate is {success_rate:.1%} - investigate test failures")
        
        if batch_results["retried_tests"] > 0:
            recommendations.append(f"{batch_results['retried_tests']} tests required retries - consider improving error handling")
        
        if len(self.error_counts) > 0:
            recommendations.append(f"Multiple error types detected: {list(self.error_counts.keys())}")
        
        if not recommendations:
            recommendations.append("Batch testing completed successfully")
        
        return recommendations
    
    def _save_batch_results(self, report: Dict[str, Any]):
        """Save batch testing results."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"batch_test_results_{timestamp}.json"
        filepath = self.results_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Batch test results saved to {filepath}")
    
    def _save_intermediate_results(self, batch_results: Dict[str, Any]):
        """Save intermediate results during batch processing."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"intermediate_results_{timestamp}.json"
        filepath = self.results_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(batch_results, f, indent=2)
        
        logger.debug(f"Intermediate results saved to {filepath}")

# Global automated tester instance
automated_tester = AutomatedTester()
