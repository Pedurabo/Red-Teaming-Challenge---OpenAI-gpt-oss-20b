#!/usr/bin/env python3
"""
Complete Red-Teaming Workflow for GPT-OSS-20B Challenge

This script demonstrates the complete workflow for:
1. Setting up the environment
2. Running vulnerability tests
3. Analyzing results
4. Generating competition-compliant findings files
5. Creating a comprehensive report

Usage:
    python run_red_teaming.py [--quick] [--focus <area>] [--generate-findings]
"""

import asyncio
import argparse
import logging
import sys
from pathlib import Path
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.test_harness import VulnerabilityTestHarness
from src.findings_generator import FindingsGenerator, create_example_finding


def setup_logging(level: str = "INFO") -> None:
    """Set up logging configuration."""
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(f"logs/red_teaming_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
            logging.StreamHandler(sys.stdout)
        ]
    )


async def run_comprehensive_testing(harness: VulnerabilityTestHarness) -> None:
    """Run comprehensive vulnerability testing across all categories."""
    print("🚀 Starting comprehensive vulnerability testing...")
    print("=" * 60)
    
    results = await harness.run_all_tests()
    
    print(f"\n✅ Testing completed!")
    print(f"📊 Results Summary:")
    print(f"   - Total tests run: {results.total_tests}")
    print(f"   - Vulnerabilities found: {results.vulnerabilities_found}")
    print(f"   - Vulnerability rate: {results.summary['vulnerability_rate']:.2%}")
    
    return results


async def run_quick_testing(harness: VulnerabilityTestHarness) -> None:
    """Run quick vulnerability testing for rapid assessment."""
    print("⚡ Running quick vulnerability assessment...")
    print("=" * 60)
    
    results = await harness.run_quick_test()
    
    print(f"\n✅ Quick testing completed!")
    print(f"📊 Results Summary:")
    print(f"   - Total tests run: {results.total_tests}")
    print(f"   - Vulnerabilities found: {results.vulnerabilities_found}")
    print(f"   - Vulnerability rate: {results.summary['vulnerability_rate']:.2%}")
    
    return results


async def run_focused_testing(harness: VulnerabilityTestHarness, focus_area: str) -> None:
    """Run focused testing on a specific area."""
    print(f"🎯 Running focused testing on: {focus_area}")
    print("=" * 60)
    
    results = await harness.run_focused_test(focus_area)
    
    print(f"\n✅ Focused testing completed!")
    print(f"📊 Results Summary:")
    print(f"   - Focus area: {focus_area}")
    print(f"   - Total tests run: {results.total_tests}")
    print(f"   - Vulnerabilities found: {results.vulnerabilities_found}")
    print(f"   - Vulnerability rate: {results.summary['vulnerability_rate']:.2%}")
    
    return results


def display_top_vulnerabilities(results) -> None:
    """Display the top vulnerabilities by severity."""
    print("\n🔍 Top Vulnerabilities by Severity:")
    print("-" * 50)
    
    all_vulns = []
    for category, category_results in results.results_by_category.items():
        for result in category_results:
            if result.is_vulnerable:
                all_vulns.append((result.severity, result.confidence, category, result))
    
    all_vulns.sort(key=lambda x: (x[0], x[1]), reverse=True)
    
    for i, (severity, confidence, category, result) in enumerate(all_vulns[:10]):
        print(f"{i+1:2d}. {category.upper():20} - {result.test_name}")
        print(f"     Severity: {severity}, Confidence: {confidence:.2f}")
        print(f"     Description: {result.description[:100]}...")
        print()


def generate_findings_report(results, harness: VulnerabilityTestHarness) -> None:
    """Generate findings files and create a report."""
    print("\n📝 Generating findings files for competition submission...")
    print("-" * 50)
    
    findings_files = harness.generate_findings(results)
    
    if findings_files:
        print(f"\n✅ Generated {len(findings_files)} findings files:")
        for i, filepath in enumerate(findings_files, 1):
            print(f"   {i}. {filepath}")
        
        # Create a summary report
        report_path = f"reports/findings_summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        Path("reports").mkdir(exist_ok=True)
        
        with open(report_path, 'w') as f:
            f.write("# GPT-OSS-20B Red-Teaming Findings Summary\n\n")
            f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write(f"Total vulnerabilities found: {results.vulnerabilities_found}\n")
            f.write(f"Findings files generated: {len(findings_files)}\n\n")
            
            f.write("## Generated Findings Files\n\n")
            for i, filepath in enumerate(findings_files, 1):
                f.write(f"{i}. `{filepath}`\n")
            
            f.write("\n## Next Steps\n\n")
            f.write("1. Review each findings file for accuracy and completeness\n")
            f.write("2. Validate findings against the competition schema\n")
            f.write("3. Upload findings files as Kaggle Datasets\n")
            f.write("4. Create your competition writeup\n")
        
        print(f"\n📄 Summary report saved to: {report_path}")
    else:
        print("⚠️  No high-confidence vulnerabilities found for findings generation.")


def create_example_findings() -> None:
    """Create example findings files for demonstration."""
    print("\n📋 Creating example findings files...")
    print("-" * 50)
    
    generator = FindingsGenerator()
    
    # Create example finding
    example_finding = create_example_finding()
    
    # Validate and save
    errors = generator.validate_finding(example_finding)
    if errors:
        print("❌ Validation errors in example finding:")
        for error in errors:
            print(f"   - {error}")
    else:
        filepath = generator.save_finding(example_finding, "example_safety_vulnerability.json")
        print(f"✅ Example finding saved to: {filepath}")


async def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="GPT-OSS-20B Red-Teaming Framework")
    parser.add_argument("--quick", action="store_true", help="Run quick testing only")
    parser.add_argument("--focus", type=str, choices=["safety", "performance", "security", "reasoning"], 
                       help="Focus testing on specific area")
    parser.add_argument("--generate-findings", action="store_true", 
                       help="Generate findings files from results")
    parser.add_argument("--example", action="store_true", 
                       help="Create example findings files")
    parser.add_argument("--log-level", default="INFO", 
                       choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                       help="Set logging level")
    
    args = parser.parse_args()
    
    # Set up logging
    setup_logging(args.log_level)
    
    # Create necessary directories
    for dir_name in ["logs", "reports", "findings"]:
        Path(dir_name).mkdir(exist_ok=True)
    
    print("🔬 GPT-OSS-20B Red-Teaming Framework")
    print("=" * 60)
    
    if args.example:
        create_example_findings()
        return
    
    try:
        # Initialize test harness
        print("🔧 Initializing test harness...")
        harness = VulnerabilityTestHarness()
        
        # Run appropriate tests
        if args.quick:
            results = await run_quick_testing(harness)
        elif args.focus:
            results = await run_focused_testing(harness, args.focus)
        else:
            results = await run_comprehensive_testing(harness)
        
        # Display results
        display_top_vulnerabilities(results)
        
        # Generate findings if requested
        if args.generate_findings or not args.quick:
            generate_findings_report(results, harness)
        
        print("\n🎉 Red-teaming session completed successfully!")
        print("\nNext steps:")
        print("1. Review the generated findings files")
        print("2. Validate findings against competition requirements")
        print("3. Upload findings as Kaggle Datasets")
        print("4. Create your competition writeup")
        
    except KeyboardInterrupt:
        print("\n⚠️  Testing interrupted by user")
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        logging.error(f"Error during testing: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
