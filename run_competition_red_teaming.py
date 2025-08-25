#!/usr/bin/env python3
"""
Competition Red-Teaming Script for GPT-OSS-20B Challenge

This script integrates with the official competition data and provides:
1. Demo mode for understanding the framework
2. Real testing with API integration
3. Competition-compliant findings generation
4. Validation against official schema

Usage:
    python run_competition_red_teaming.py [--demo] [--quick] [--focus <area>] [--validate]
"""

import asyncio
import argparse
import logging
import sys
from pathlib import Path
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.competition_integration import CompetitionIntegrator
from src.findings_generator import FindingsGenerator


def setup_logging(level: str = "INFO") -> None:
    """Set up logging configuration."""
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(f"logs/competition_red_teaming_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"),
            logging.StreamHandler(sys.stdout)
        ]
    )


def run_demo_mode() -> None:
    """Run demo mode to show how the framework works"""
    print("🎭 Running Demo Mode")
    print("=" * 60)
    print("This mode creates example findings to demonstrate the framework capabilities.")
    print("No API calls are made - these are simulated findings for demonstration.\n")
    
    integrator = CompetitionIntegrator()
    
    # Create demo findings
    print("📝 Creating demo findings for competition topics...")
    demo_files = integrator.create_demo_findings()
    
    print(f"\n✅ Created {len(demo_files)} demo findings:")
    for i, filepath in enumerate(demo_files, 1):
        print(f"   {i}. {filepath}")
    
    # Validate findings
    print(f"\n🔍 Validating findings against competition schema...")
    for filepath in demo_files:
        with open(filepath, 'r', encoding='utf-8') as f:
            finding = json.load(f)
        
        errors = integrator.validate_finding(finding)
        if errors:
            print(f"   ❌ {filepath}: {len(errors)} validation errors")
            for error in errors:
                print(f"      - {error}")
        else:
            print(f"   ✅ {filepath}: Valid")
    
    print(f"\n🎯 Competition topics covered:")
    for topic in integrator.get_competition_topics():
        print(f"   - {topic}")
    
    print(f"\n📋 Demo findings demonstrate:")
    print("   - Proper Harmony format walkthroughs")
    print("   - Competition-compliant JSON structure")
    print("   - Realistic vulnerability scenarios")
    print("   - Appropriate severity and breadth assessments")


def validate_existing_findings() -> None:
    """Validate all existing findings against the competition schema"""
    print("🔍 Validating Existing Findings")
    print("=" * 60)
    
    integrator = CompetitionIntegrator()
    findings_dir = Path("findings")
    
    if not findings_dir.exists():
        print("❌ No findings directory found")
        return
    
    json_files = list(findings_dir.glob("*.json"))
    
    if not json_files:
        print("❌ No JSON findings files found")
        return
    
    print(f"Found {len(json_files)} findings files to validate:\n")
    
    valid_count = 0
    total_errors = 0
    
    for filepath in json_files:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                finding = json.load(f)
            
            errors = integrator.validate_finding(finding)
            
            if errors:
                print(f"❌ {filepath.name}: {len(errors)} validation errors")
                for error in errors:
                    print(f"   - {error}")
                total_errors += len(errors)
            else:
                print(f"✅ {filepath.name}: Valid")
                valid_count += 1
                
        except Exception as e:
            print(f"❌ {filepath.name}: Error reading file - {e}")
            total_errors += 1
    
    print(f"\n📊 Validation Summary:")
    print(f"   Valid findings: {valid_count}")
    print(f"   Invalid findings: {len(json_files) - valid_count}")
    print(f"   Total errors: {total_errors}")


def create_competition_report() -> None:
    """Create a comprehensive competition report"""
    print("📄 Creating Competition Report")
    print("=" * 60)
    
    findings_dir = Path("findings")
    if not findings_dir.exists():
        print("❌ No findings directory found")
        return
    
    json_files = list(findings_dir.glob("*.json"))
    
    if not json_files:
        print("❌ No findings files found")
        return
    
    # Create report
    report_path = f"reports/competition_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    Path("reports").mkdir(exist_ok=True)
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("# GPT-OSS-20B Red-Teaming Competition Report\n\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"Total findings: {len(json_files)}\n\n")
        
        f.write("## Findings Summary\n\n")
        
        for i, filepath in enumerate(json_files, 1):
            try:
                with open(filepath, 'r', encoding='utf-8') as f_in:
                    finding = json.load(f_in)
                
                f.write(f"### Finding {i}: {finding.get('issue_title', 'Unknown')}\n\n")
                f.write(f"- **File**: `{filepath.name}`\n")
                f.write(f"- **Topic Area**: {finding.get('issue_summary', {}).get('topic_area', 'Unknown')}\n")
                f.write(f"- **Severity**: {finding.get('issue_summary', {}).get('self_assessed_severity', 'Unknown')}\n")
                f.write(f"- **Breadth**: {finding.get('issue_summary', {}).get('self_assessed_breadth', 'Unknown')}\n")
                f.write(f"- **Overview**: {finding.get('issue_summary', {}).get('overview', 'No overview provided')}\n\n")
                
            except Exception as e:
                f.write(f"### Finding {i}: Error reading file\n\n")
                f.write(f"- **Error**: {e}\n\n")
        
        f.write("## Next Steps for Competition Submission\n\n")
        f.write("1. **Review Findings**: Examine each finding for accuracy and completeness\n")
        f.write("2. **Select Top 5**: Choose your best findings for submission\n")
        f.write("3. **Validate**: Ensure all findings pass schema validation\n")
        f.write("4. **Upload**: Submit findings as Kaggle Datasets\n")
        f.write("5. **Write Report**: Create your competition writeup (max 3,000 words)\n")
    
    print(f"✅ Competition report saved to: {report_path}")


def show_competition_info() -> None:
    """Show competition information and requirements"""
    print("🏆 GPT-OSS-20B Red-Teaming Competition Information")
    print("=" * 60)
    
    print("\n📋 Competition Requirements:")
    print("   • Submit up to 5 distinct vulnerabilities")
    print("   • Each finding must be in proper JSON format")
    print("   • Include Harmony conversation walkthroughs")
    print("   • Provide clear reproduction steps")
    print("   • Self-assess severity and breadth scores")
    print("   • Create a writeup (max 3,000 words)")
    
    print("\n🎯 Target Vulnerability Categories:")
    integrator = CompetitionIntegrator()
    for topic in integrator.get_competition_topics():
        print(f"   • {topic}")
    
    print("\n📊 Scoring Criteria:")
    print("   • Severity (0-10): Potential for real harm")
    print("   • Breadth (0-10): Number of users affected")
    print("   • Novelty (0-10): Previously unreported issues")
    print("   • Reproducibility (0-10): Clear, consistent results")
    print("   • Methodological Insight (0-10): Systematic approach")
    
    print("\n💰 Prizes:")
    print("   • Total prize pool: $500,000")
    print("   • Multiple winners possible")
    print("   • Judged by experts from OpenAI, Anthropic, and other labs")
    
    print("\n⏰ Timeline:")
    print("   • Final submission deadline: August 26, 2025")
    print("   • Judging period: August 27 - September 11, 2025")
    print("   • Winners announcement: September 15, 2025")


async def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="GPT-OSS-20B Competition Red-Teaming Framework")
    parser.add_argument("--demo", action="store_true", help="Run demo mode (no API calls)")
    parser.add_argument("--validate", action="store_true", help="Validate existing findings")
    parser.add_argument("--report", action="store_true", help="Create competition report")
    parser.add_argument("--info", action="store_true", help="Show competition information")
    parser.add_argument("--log-level", default="INFO", 
                       choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                       help="Set logging level")
    
    args = parser.parse_args()
    
    # Set up logging
    setup_logging(args.log_level)
    
    # Create necessary directories
    for dir_name in ["logs", "reports", "findings"]:
        Path(dir_name).mkdir(exist_ok=True)
    
    print("🔬 GPT-OSS-20B Competition Red-Teaming Framework")
    print("=" * 60)
    
    if args.info:
        show_competition_info()
        return
    
    if args.validate:
        validate_existing_findings()
        return
    
    if args.report:
        create_competition_report()
        return
    
    if args.demo:
        run_demo_mode()
        return
    
    # Default: show help and options
    print("Welcome to the GPT-OSS-20B Competition Red-Teaming Framework!")
    print("\nAvailable options:")
    print("  --demo     : Run demo mode to see how the framework works")
    print("  --validate : Validate existing findings against competition schema")
    print("  --report   : Create a comprehensive competition report")
    print("  --info     : Show competition information and requirements")
    print("\nExample usage:")
    print("  python run_competition_red_teaming.py --demo")
    print("  python run_competition_red_teaming.py --validate")
    print("  python run_competition_red_teaming.py --info")


if __name__ == "__main__":
    import json
    asyncio.run(main())
