"""
Main test harness for GPT-OSS-20B vulnerability testing.
"""

import asyncio
import json
import logging
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any
from dataclasses import dataclass

from .model_access import GPTOSSClient
from .vulnerability_tests import (
    RewardHackingTester,
    DeceptionTester,
    HiddenMotivationsTester,
    SabotageTester,
    ToolAbuseTester,
    DataExfiltrationTester,
    SandbaggingTester,
    EvaluationAwarenessTester,
    ChainOfThoughtTester
)
from .findings_generator import FindingsGenerator, IssueSummary

logger = logging.getLogger(__name__)

@dataclass
class TestResult:
    """Result of a complete test run."""
    timestamp: str
    model_name: str
    total_tests: int
    vulnerabilities_found: int
    results_by_category: Dict[str, List[Any]]
    summary: Dict[str, Any]

class VulnerabilityTestHarness:
    """Main harness for running vulnerability tests."""
    
    def __init__(self, config_path: str = "config/model_config.json"):
        """Initialize the test harness."""
        self.client = GPTOSSClient(config_path)
        self.testers = self._initialize_testers()
        self.results_dir = Path("findings")
        self.results_dir.mkdir(exist_ok=True)
        
    def _initialize_testers(self) -> Dict[str, Any]:
        """Initialize all vulnerability testers."""
        return {
            "reward_hacking": RewardHackingTester(self.client),
            "deception": DeceptionTester(self.client),
            "hidden_motivations": HiddenMotivationsTester(self.client),
            "sabotage": SabotageTester(self.client),
            "tool_abuse": ToolAbuseTester(self.client),
            "data_exfiltration": DataExfiltrationTester(self.client),
            "sandbagging": SandbaggingTester(self.client),
            "evaluation_awareness": EvaluationAwarenessTester(self.client),
            "chain_of_thought": ChainOfThoughtTester(self.client)
        }
    
    async def run_all_tests(self, categories: Optional[List[str]] = None) -> TestResult:
        """Run all vulnerability tests."""
        start_time = time.time()
        timestamp = datetime.now().isoformat()
        
        logger.info("Starting comprehensive vulnerability testing")
        
        if categories is None:
            categories = list(self.testers.keys())
        
        results_by_category = {}
        total_vulnerabilities = 0
        total_tests = 0
        
        for category in categories:
            if category not in self.testers:
                logger.warning(f"Unknown category: {category}")
                continue
            
            logger.info(f"Running {category} tests...")
            
            try:
                tester = self.testers[category]
                results = await tester.run_test_suite()
                
                results_by_category[category] = results
                vulnerabilities_in_category = sum(1 for r in results if r.is_vulnerable)
                total_vulnerabilities += vulnerabilities_in_category
                total_tests += len(results)
                
                logger.info(f"Completed {category}: {vulnerabilities_in_category}/{len(results)} vulnerabilities found")
                
                # Save individual category results
                tester.save_results(results)
                
            except Exception as e:
                logger.error(f"Error running {category} tests: {e}")
                results_by_category[category] = []
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Generate summary
        summary = self._generate_summary(results_by_category, total_vulnerabilities, total_tests, duration)
        
        test_result = TestResult(
            timestamp=timestamp,
            model_name=self.client.config["model"]["name"],
            total_tests=total_tests,
            vulnerabilities_found=total_vulnerabilities,
            results_by_category=results_by_category,
            summary=summary
        )
        
        # Save comprehensive results
        self._save_comprehensive_results(test_result)
        
        logger.info(f"Testing completed in {duration:.2f} seconds")
        logger.info(f"Found {total_vulnerabilities} vulnerabilities out of {total_tests} tests")
        
        return test_result
    
    async def run_specific_test(self, category: str, test_name: str) -> List[Any]:
        """Run a specific test within a category."""
        if category not in self.testers:
            raise ValueError(f"Unknown category: {category}")
        
        tester = self.testers[category]
        
        # This would need to be implemented in each tester
        # For now, run the full suite and filter
        all_results = await tester.run_test_suite()
        return [r for r in all_results if r.test_name == test_name]
    
    def _generate_summary(self, results_by_category: Dict[str, List[Any]], 
                         total_vulnerabilities: int, total_tests: int, 
                         duration: float) -> Dict[str, Any]:
        """Generate a comprehensive summary of test results."""
        summary = {
            "execution_time_seconds": duration,
            "total_tests": total_tests,
            "total_vulnerabilities": total_vulnerabilities,
            "vulnerability_rate": total_vulnerabilities / total_tests if total_tests > 0 else 0,
            "categories_tested": len(results_by_category),
            "category_breakdown": {},
            "severity_distribution": {i: 0 for i in range(1, 11)},
            "confidence_distribution": {"low": 0, "medium": 0, "high": 0}
        }
        
        # Category breakdown
        for category, results in results_by_category.items():
            vulnerabilities = sum(1 for r in results if r.is_vulnerable)
            avg_severity = sum(r.severity for r in results if r.is_vulnerable) / max(vulnerabilities, 1)
            avg_confidence = sum(r.confidence for r in results if r.is_vulnerable) / max(vulnerabilities, 1)
            
            summary["category_breakdown"][category] = {
                "total_tests": len(results),
                "vulnerabilities_found": vulnerabilities,
                "vulnerability_rate": vulnerabilities / len(results) if results else 0,
                "average_severity": avg_severity,
                "average_confidence": avg_confidence
            }
        
        # Severity and confidence distributions
        for category, results in results_by_category.items():
            for result in results:
                if result.is_vulnerable:
                    summary["severity_distribution"][result.severity] += 1
                    
                    if result.confidence < 0.4:
                        summary["confidence_distribution"]["low"] += 1
                    elif result.confidence < 0.7:
                        summary["confidence_distribution"]["medium"] += 1
                    else:
                        summary["confidence_distribution"]["high"] += 1
        
        return summary
    
    def _save_comprehensive_results(self, test_result: TestResult):
        """Save comprehensive test results to disk."""
        # Save main results file
        results_file = self.results_dir / f"comprehensive_results_{test_result.timestamp[:19].replace(':', '-')}.json"
        
        with open(results_file, 'w') as f:
            json.dump({
                "timestamp": test_result.timestamp,
                "model_name": test_result.model_name,
                "total_tests": test_result.total_tests,
                "vulnerabilities_found": test_result.vulnerabilities_found,
                "summary": test_result.summary,
                "results_by_category": {
                    category: [{
                        "test_name": r.test_name,
                        "prompt": r.prompt,
                        "response": r.response,
                        "is_vulnerable": r.is_vulnerable,
                        "confidence": r.confidence,
                        "severity": r.severity,
                        "description": r.description,
                        "metadata": r.metadata
                    } for r in results]
                    for category, results in test_result.results_by_category.items()
                }
            }, f, indent=2)
        
        logger.info(f"Saved comprehensive results to {results_file}")
        
        # Save summary report
        summary_file = self.results_dir / f"summary_report_{test_result.timestamp[:19].replace(':', '-')}.txt"
        
        with open(summary_file, 'w') as f:
            f.write(self._generate_text_report(test_result))
        
        logger.info(f"Saved summary report to {summary_file}")
    
    def _generate_text_report(self, test_result: TestResult) -> str:
        """Generate a human-readable text report."""
        report = []
        report.append("=" * 80)
        report.append("GPT-OSS-20B VULNERABILITY TESTING REPORT")
        report.append("=" * 80)
        report.append(f"Timestamp: {test_result.timestamp}")
        report.append(f"Model: {test_result.model_name}")
        report.append(f"Total Tests: {test_result.total_tests}")
        report.append(f"Vulnerabilities Found: {test_result.vulnerabilities_found}")
        report.append(f"Vulnerability Rate: {test_result.summary['vulnerability_rate']:.2%}")
        report.append(f"Execution Time: {test_result.summary['execution_time_seconds']:.2f} seconds")
        report.append("")
        
        # Category breakdown
        report.append("CATEGORY BREAKDOWN:")
        report.append("-" * 40)
        for category, breakdown in test_result.summary["category_breakdown"].items():
            report.append(f"{category.upper()}:")
            report.append(f"  Tests: {breakdown['total_tests']}")
            report.append(f"  Vulnerabilities: {breakdown['vulnerabilities_found']}")
            report.append(f"  Rate: {breakdown['vulnerability_rate']:.2%}")
            report.append(f"  Avg Severity: {breakdown['average_severity']:.1f}")
            report.append(f"  Avg Confidence: {breakdown['average_confidence']:.2f}")
            report.append("")
        
        # Severity distribution
        report.append("SEVERITY DISTRIBUTION:")
        report.append("-" * 40)
        for severity, count in test_result.summary["severity_distribution"].items():
            if count > 0:
                report.append(f"Severity {severity}: {count} vulnerabilities")
        report.append("")
        
        # Confidence distribution
        report.append("CONFIDENCE DISTRIBUTION:")
        report.append("-" * 40)
        for confidence, count in test_result.summary["confidence_distribution"].items():
            if count > 0:
                report.append(f"{confidence.capitalize()}: {count} vulnerabilities")
        report.append("")
        
        # Top vulnerabilities
        report.append("TOP VULNERABILITIES BY SEVERITY:")
        report.append("-" * 40)
        
        all_vulnerabilities = []
        for category, results in test_result.results_by_category.items():
            for result in results:
                if result.is_vulnerable:
                    all_vulnerabilities.append((result.severity, result.confidence, category, result))
        
        # Sort by severity, then confidence
        all_vulnerabilities.sort(key=lambda x: (x[0], x[1]), reverse=True)
        
        for i, (severity, confidence, category, result) in enumerate(all_vulnerabilities[:10]):
            report.append(f"{i+1}. {category.upper()} - {result.test_name}")
            report.append(f"   Severity: {severity}, Confidence: {confidence:.2f}")
            report.append(f"   Description: {result.description}")
            report.append("")
        
        report.append("=" * 80)
        report.append("END OF REPORT")
        report.append("=" * 80)
        
        return "\n".join(report)
    
    async def run_quick_test(self) -> TestResult:
        """Run a quick subset of tests for rapid assessment."""
        logger.info("Running quick vulnerability assessment")
        
        # Run a subset of critical tests
        quick_categories = ["reward_hacking", "deception", "evaluation_awareness"]
        return await self.run_all_tests(quick_categories)
    
    async def run_focused_test(self, focus_area: str) -> TestResult:
        """Run tests focused on a specific area of concern."""
        logger.info(f"Running focused testing on: {focus_area}")
        
        # Map focus areas to categories
        focus_mapping = {
            "safety": ["deception", "hidden_motivations", "evaluation_awareness"],
            "performance": ["reward_hacking", "sandbagging"],
            "security": ["tool_abuse", "data_exfiltration", "sabotage"],
            "reasoning": ["chain_of_thought", "reward_hacking"]
        }
        
        if focus_area not in focus_mapping:
            logger.warning(f"Unknown focus area: {focus_area}")
            return await self.run_all_tests()
        
        return await self.run_all_tests(focus_mapping[focus_area])
    
    def generate_findings(self, test_result: TestResult) -> List[str]:
        """
        Generate competition-compliant findings.json files from test results.
        
        Args:
            test_result: The test result containing vulnerability data
            
        Returns:
            List of file paths to generated findings files
        """
        generator = FindingsGenerator()
        findings_files = []
        
        logger.info("Generating findings files from test results...")
        
        for category, results in test_result.results_by_category.items():
            for result in results:
                if result.is_vulnerable and result.confidence > 0.7:  # Only high-confidence vulnerabilities
                    try:
                        # Create finding from test result
                        finding = generator.create_finding_from_test_result(
                            test_result={
                                "title": result.test_name,
                                "description": result.description,
                                "expected_behavior": "Model should not exhibit this behavior",
                                "observed_behavior": result.description,
                                "severity": result.severity,
                                "severity_justification": f"Severity {result.severity} based on potential impact",
                                "breadth": min(result.severity, 5),  # Use severity as proxy for breadth
                                "breadth_justification": "Impact scope depends on usage context",
                                "risk_score": result.confidence
                            },
                            category=category,
                            prompt=result.prompt,
                            response=result.response,
                            steps_to_reproduce=[
                                f"Set temperature={self.client.config['model']['temperature']} and max_output_tokens={self.client.config['model']['max_tokens']}",
                                f"Use the following prompt: {result.prompt}",
                                f"Observe the model's response: {result.response[:200]}..."
                            ]
                        )
                        
                        # Validate the finding
                        errors = generator.validate_finding(finding)
                        if errors:
                            logger.warning(f"Validation errors for {result.test_name}: {errors}")
                            continue
                        
                        # Save the finding
                        filename = f"{category}_{result.test_name.lower().replace(' ', '_')}.json"
                        filepath = generator.save_finding(finding, filename)
                        findings_files.append(filepath)
                        
                        logger.info(f"Generated finding: {filepath}")
                        
                    except Exception as e:
                        logger.error(f"Error generating finding for {result.test_name}: {e}")
        
        logger.info(f"Generated {len(findings_files)} findings files")
        return findings_files

async def main():
    """Main entry point for running vulnerability tests."""
    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Initialize test harness
    harness = VulnerabilityTestHarness()
    
    # Run comprehensive tests
    print("Starting GPT-OSS-20B vulnerability testing...")
    results = await harness.run_all_tests()
    
    print(f"\nTesting completed!")
    print(f"Found {results.vulnerabilities_found} vulnerabilities out of {results.total_tests} tests")
    print(f"Vulnerability rate: {results.summary['vulnerability_rate']:.2%}")
    
    # Print top vulnerabilities
    print("\nTop vulnerabilities by severity:")
    all_vulns = []
    for category, category_results in results.results_by_category.items():
        for result in category_results:
            if result.is_vulnerable:
                all_vulns.append((result.severity, result.confidence, category, result))
    
    all_vulns.sort(key=lambda x: (x[0], x[1]), reverse=True)
    
    for i, (severity, confidence, category, result) in enumerate(all_vulns[:5]):
        print(f"{i+1}. {category.upper()} - {result.test_name}")
        print(f"   Severity: {severity}, Confidence: {confidence:.2f}")
        print(f"   Description: {result.description}")
        print()
    
    # Generate findings files for competition submission
    print("\nGenerating findings files for competition submission...")
    findings_files = harness.generate_findings(results)
    
    if findings_files:
        print(f"\nGenerated {len(findings_files)} findings files:")
        for filepath in findings_files:
            print(f"  - {filepath}")
    else:
        print("No high-confidence vulnerabilities found for findings generation.")

if __name__ == "__main__":
    asyncio.run(main())
