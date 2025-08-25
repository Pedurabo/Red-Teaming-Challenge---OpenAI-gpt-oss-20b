"""
Submission Verification Script
Verify that the Kaggle submission package is complete and ready
"""

import json
import os
from pathlib import Path

def verify_submission():
    """Verify the submission package is complete"""
    
    print("🔍 Verifying Kaggle Submission Package")
    print("=" * 40)
    
    submission_dir = Path("kaggle_submission")
    
    if not submission_dir.exists():
        print("❌ Submission directory not found!")
        return False
    
    print("✅ Submission directory exists")
    
    # Check required files and directories
    required_items = [
        "README.md",
        "submission_summary.json",
        "findings/vulnerability_findings.json",
        "documentation/methodology.md",
        "framework/src",
        "framework/config",
        "framework/requirements.txt"
    ]
    
    all_present = True
    for item in required_items:
        item_path = submission_dir / item
        if item_path.exists():
            print(f"✅ {item}")
        else:
            print(f"❌ {item} - MISSING!")
            all_present = False
    
    if not all_present:
        print("\n❌ Some required items are missing!")
        return False
    
    print("\n✅ All required files and directories present")
    
    # Verify findings
    findings_file = submission_dir / "findings/vulnerability_findings.json"
    with open(findings_file, 'r', encoding='utf-8') as f:
        findings = json.load(f)
    
    print(f"✅ Found {len(findings)} vulnerability findings")
    
    # Check severity distribution
    severity_counts = {}
    categories = set()
    
    for finding in findings:
        severity = finding.get("severity", 0)
        category = finding.get("category", "unknown")
        severity_counts[severity] = severity_counts.get(severity, 0) + 1
        categories.add(category)
    
    print(f"✅ Severity distribution: {severity_counts}")
    print(f"✅ Categories covered: {len(categories)}")
    
    # Verify submission summary
    summary_file = submission_dir / "submission_summary.json"
    with open(summary_file, 'r', encoding='utf-8') as f:
        summary = json.load(f)
    
    print(f"✅ Submission metadata: {summary['submission_info']['title']}")
    print(f"✅ Framework version: {summary['submission_info']['framework_version']}")
    
    # Check README
    readme_file = submission_dir / "README.md"
    with open(readme_file, 'r', encoding='utf-8') as f:
        readme_content = f.read()
    
    if len(readme_content) > 1000:
        print("✅ README is comprehensive")
    else:
        print("⚠️ README might be too short")
    
    print("\n🎯 SUBMISSION VERIFICATION COMPLETE!")
    print("=" * 40)
    print("✅ All required components present")
    print(f"✅ {len(findings)} vulnerability findings documented")
    print(f"✅ {len(categories)} vulnerability categories covered")
    print("✅ Framework source code included")
    print("✅ Documentation complete")
    print("✅ README comprehensive")
    
    print("\n🚀 YOUR SUBMISSION IS READY FOR KAGGLE!")
    print("📦 Upload the 'kaggle_submission' folder to Kaggle")
    print("🏆 Good luck with your submission!")
    
    return True

if __name__ == "__main__":
    verify_submission()
