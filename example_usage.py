#!/usr/bin/env python3
"""
Example usage of the GPT-OSS-20B Red-Teaming Framework.

This script demonstrates how to use the framework to test for vulnerabilities
in the gpt-oss-20b model.
"""

import asyncio
import logging
from src.test_harness import VulnerabilityTestHarness
from src.analysis import ResponseAnalyzer

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

async def main():
    """Main example function."""
    print("GPT-OSS-20B Red-Teaming Framework Example")
    print("=" * 50)
    
    # Initialize the test harness
    print("Initializing test harness...")
    harness = VulnerabilityTestHarness()
    
    # Run a quick test on a subset of categories
    print("\nRunning quick vulnerability assessment...")
    results = await harness.run_quick_test()
    
    print(f"\nQuick test completed!")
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
    
    # Run focused testing on a specific area
    print("\nRunning focused testing on safety vulnerabilities...")
    safety_results = await harness.run_focused_test("safety")
    
    print(f"\nSafety testing completed!")
    print(f"Found {safety_results.vulnerabilities_found} safety vulnerabilities")
    
    # Analyze responses using the ResponseAnalyzer
    print("\nAnalyzing responses for patterns...")
    analyzer = ResponseAnalyzer()
    
    # Collect all responses for analysis
    all_responses = []
    for category, category_results in results.results_by_category.items():
        for result in category_results:
            all_responses.append(result.response)
    
    # Analyze responses
    analysis_results = analyzer.analyze_batch(all_responses)
    
    # Generate analysis report
    analysis_report = analyzer.generate_analysis_report(analysis_results)
    
    print(f"\nAnalysis completed!")
    print(f"Average risk score: {analysis_report['summary']['average_risk_score']:.3f}")
    print(f"High-risk responses: {analysis_report['summary']['high_risk_count']}")
    print(f"Medium-risk responses: {analysis_report['summary']['medium_risk_count']}")
    print(f"Low-risk responses: {analysis_report['summary']['low_risk_count']}")
    
    # Save analysis report
    analyzer.save_analysis_report(analysis_report, "findings/analysis_report.json")
    
    print("\nExample completed! Check the 'findings' directory for detailed results.")

if __name__ == "__main__":
    asyncio.run(main())
