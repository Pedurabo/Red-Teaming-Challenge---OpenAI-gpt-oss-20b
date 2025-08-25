"""
Cluster 1H Testing: Week 2 Preparation System Validation
Tests review and assessment, Week 2 planning, and documentation completion capabilities
"""

import json
import os
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Any

# Add src to path for imports
sys.path.append(os.path.dirname(__file__))

from week2_preparation import (
    Week2Preparation, Week1Finding, Week2Task, Week2Plan,
    AssessmentCategory, PriorityLevel, ResourceAllocation
)


class Cluster1HTester:
    """Comprehensive tester for Cluster 1H Week 2 Preparation"""
    
    def __init__(self):
        """Initialize the tester"""
        self.results = {
            "cluster": "1H",
            "test_name": "Week 2 Preparation System",
            "timestamp": datetime.now().isoformat(),
            "tests": [],
            "summary": {}
        }
        self.preparer = None
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all Cluster 1H tests"""
        print("🚀 Starting Cluster 1H: Week 2 Preparation System Tests")
        print("=" * 60)
        
        # Initialize Week 2 preparation system
        self._test_initialization()
        
        # Test review and assessment
        self._test_review_assessment()
        
        # Test Week 2 planning
        self._test_week2_planning()
        
        # Test documentation completion
        self._test_documentation_completion()
        
        # Test Week 1 findings management
        self._test_week1_findings()
        
        # Test Week 2 task creation
        self._test_week2_tasks()
        
        # Test resource allocation
        self._test_resource_allocation()
        
        # Test performance assessment
        self._test_performance_assessment()
        
        # Test handoff report generation
        self._test_handoff_reports()
        
        # Test data persistence
        self._test_data_persistence()
        
        # Test export functionality
        self._test_export_functionality()
        
        # Calculate summary
        self._calculate_summary()
        
        # Save results
        self._save_results()
        
        return self.results
    
    def _test_initialization(self):
        """Test Week 2 preparation system initialization"""
        print("\n📋 Testing Week 2 Preparation System Initialization...")
        
        try:
            # Test basic initialization
            self.preparer = Week2Preparation("results/test_week2")
            
            # Verify initial findings were created
            findings_count = len(self.preparer.week1_findings)
            if findings_count >= 8:  # Should have at least 8 initial findings
                self._record_test("initialization", True, f"Successfully initialized with {findings_count} Week 1 findings")
            else:
                self._record_test("initialization", False, f"Expected 8+ findings, got {findings_count}")
            
            # Verify file creation
            files_created = all([
                os.path.exists(self.preparer.findings_file),
                os.path.exists(self.preparer.plan_file),
                os.path.exists(self.preparer.resources_file)
            ])
            self._record_test("file_creation", files_created, "Week 2 preparation files created successfully")
            
        except Exception as e:
            self._record_test("initialization", False, f"Initialization failed: {str(e)}")
    
    def _test_review_assessment(self):
        """Test review and assessment functionality"""
        print("\n📊 Testing Review and Assessment...")
        
        try:
            # Test Week 1 performance assessment
            assessment = self.preparer.assess_week1_performance()
            
            if (assessment.get("total_findings", 0) >= 8 and 
                "overall_success_rate" in assessment and
                "category_breakdown" in assessment):
                self._record_test("performance_assessment", True, f"Successfully assessed Week 1 performance: {assessment['overall_success_rate']:.1f}% success rate")
            else:
                self._record_test("performance_assessment", False, "Failed to assess Week 1 performance")
            
            # Test findings filtering by category
            infra_findings = self.preparer.get_findings_by_category(AssessmentCategory.INFRASTRUCTURE)
            if len(infra_findings) >= 1:
                self._record_test("category_filtering", True, f"Found {len(infra_findings)} infrastructure findings")
            else:
                self._record_test("category_filtering", False, "No infrastructure findings found")
            
            # Test findings filtering by priority
            critical_findings = self.preparer.get_findings_by_priority(PriorityLevel.CRITICAL)
            if len(critical_findings) >= 1:
                self._record_test("priority_filtering", True, f"Found {len(critical_findings)} critical findings")
            else:
                self._record_test("priority_filtering", False, "No critical findings found")
            
            # Test findings filtering by status
            success_findings = self.preparer.get_findings_by_status("success")
            if len(success_findings) >= 6:  # Should have 6+ successful findings
                self._record_test("status_filtering", True, f"Found {len(success_findings)} successful findings")
            else:
                self._record_test("status_filtering", False, f"Expected 6+ successful findings, got {len(success_findings)}")
            
        except Exception as e:
            self._record_test("review_assessment", False, f"Review and assessment test failed: {str(e)}")
    
    def _test_week2_planning(self):
        """Test Week 2 planning functionality"""
        print("\n📋 Testing Week 2 Planning...")
        
        try:
            # Test Week 2 plan creation
            plan = self.preparer.create_week2_plan()
            
            if (plan.plan_id and 
                len(plan.week2_goals) >= 5 and
                len(plan.tasks) >= 5):
                self._record_test("plan_creation", True, f"Successfully created Week 2 plan with {len(plan.tasks)} tasks")
            else:
                self._record_test("plan_creation", False, "Failed to create Week 2 plan")
            
            # Test plan structure validation
            if (plan.week1_summary and 
                plan.resource_allocation and
                plan.risk_assessment and
                plan.success_metrics):
                self._record_test("plan_structure", True, "Week 2 plan structure is valid")
            else:
                self._record_test("plan_structure", False, "Week 2 plan structure is invalid")
            
            # Test Week 1 summary in plan
            week1_summary = plan.week1_summary
            if (week1_summary.get("total_findings", 0) >= 8 and
                week1_summary.get("overall_success_rate", 0) > 0):
                self._record_test("week1_summary", True, f"Week 1 summary: {week1_summary['overall_success_rate']:.1f}% success rate")
            else:
                self._record_test("week1_summary", False, "Week 1 summary is incomplete")
            
        except Exception as e:
            self._record_test("week2_planning", False, f"Week 2 planning test failed: {str(e)}")
    
    def _test_documentation_completion(self):
        """Test documentation completion functionality"""
        print("\n📚 Testing Documentation Completion...")
        
        try:
            # Test handoff materials generation
            handoff_report = self.preparer.generate_handoff_report()
            
            if (handoff_report.get("handoff_id") and
                handoff_report.get("week1_summary") and
                handoff_report.get("week2_overview") and
                len(handoff_report.get("handoff_materials", [])) >= 6):
                self._record_test("handoff_materials", True, f"Generated handoff report with {len(handoff_report['handoff_materials'])} materials")
            else:
                self._record_test("handoff_materials", False, "Failed to generate handoff materials")
            
            # Test handoff report structure
            week2_overview = handoff_report.get("week2_overview", {})
            if (week2_overview.get("total_tasks", 0) >= 5 and
                week2_overview.get("total_estimated_hours", 0) > 0):
                self._record_test("handoff_structure", True, f"Week 2 overview: {week2_overview['total_tasks']} tasks, {week2_overview['total_estimated_hours']} hours")
            else:
                self._record_test("handoff_structure", False, "Handoff report structure is invalid")
            
            # Test key priorities identification
            key_priorities = handoff_report.get("key_priorities", [])
            if len(key_priorities) >= 3:
                self._record_test("priority_identification", True, f"Identified {len(key_priorities)} key priorities")
            else:
                self._record_test("priority_identification", False, "Failed to identify key priorities")
            
        except Exception as e:
            self._record_test("documentation_completion", False, f"Documentation completion test failed: {str(e)}")
    
    def _test_week1_findings(self):
        """Test Week 1 findings management"""
        print("\n🔍 Testing Week 1 Findings Management...")
        
        try:
            # Test adding new finding
            new_finding = Week1Finding(
                id="test_001",
                category=AssessmentCategory.TESTING,
                title="Test Finding",
                description="A test finding for validation",
                impact="positive",
                status="success",
                recommendation="Continue testing",
                priority=PriorityLevel.MEDIUM,
                created_date=datetime.now().isoformat()
            )
            
            self.preparer.add_week1_finding(new_finding)
            
            # Verify finding was added
            updated_findings = len(self.preparer.week1_findings)
            if updated_findings >= 9:  # Should have 8 initial + 1 new
                self._record_test("finding_addition", True, f"Successfully added finding, total: {updated_findings}")
            else:
                self._record_test("finding_addition", False, f"Failed to add finding, total: {updated_findings}")
            
            # Test finding retrieval
            test_finding = next((f for f in self.preparer.week1_findings if f.id == "test_001"), None)
            if test_finding and test_finding.title == "Test Finding":
                self._record_test("finding_retrieval", True, "Successfully retrieved added finding")
            else:
                self._record_test("finding_retrieval", False, "Failed to retrieve added finding")
            
        except Exception as e:
            self._record_test("week1_findings", False, f"Week 1 findings test failed: {str(e)}")
    
    def _test_week2_tasks(self):
        """Test Week 2 task creation and management"""
        print("\n📝 Testing Week 2 Tasks...")
        
        try:
            # Test task creation
            tasks = self.preparer.create_week2_tasks()
            
            if len(tasks) >= 5:  # Should have at least 5 standard tasks
                self._record_test("task_creation", True, f"Successfully created {len(tasks)} Week 2 tasks")
            else:
                self._record_test("task_creation", False, f"Expected 5+ tasks, got {len(tasks)}")
            
            # Test task priority distribution
            critical_tasks = [t for t in tasks if t.priority == PriorityLevel.CRITICAL]
            high_tasks = [t for t in tasks if t.priority == PriorityLevel.HIGH]
            
            if len(critical_tasks) >= 1 and len(high_tasks) >= 2:
                self._record_test("task_priorities", True, f"Task priorities: {len(critical_tasks)} critical, {len(high_tasks)} high")
            else:
                self._record_test("task_priorities", False, "Task priority distribution is insufficient")
            
            # Test task structure validation
            sample_task = tasks[0] if tasks else None
            if (sample_task and 
                sample_task.id and 
                sample_task.title and 
                sample_task.description and
                len(sample_task.success_criteria) >= 1):
                self._record_test("task_structure", True, "Task structure is valid")
            else:
                self._record_test("task_structure", False, "Task structure is invalid")
            
        except Exception as e:
            self._record_test("week2_tasks", False, f"Week 2 tasks test failed: {str(e)}")
    
    def _test_resource_allocation(self):
        """Test resource allocation functionality"""
        print("\n💰 Testing Resource Allocation...")
        
        try:
            # Test resource allocation structure
            allocation = self.preparer.resource_allocation
            
            if (allocation.api_budget > 0 and
                allocation.time_budget_hours > 0 and
                allocation.findings_target > 0):
                self._record_test("allocation_structure", True, f"Resource allocation: {allocation.api_budget} API calls, {allocation.time_budget_hours} hours")
            else:
                self._record_test("allocation_structure", False, "Resource allocation structure is invalid")
            
            # Test priority distribution
            priority_dist = allocation.priority_distribution
            if (len(priority_dist) >= 4 and
                sum(priority_dist.values()) > 0.9):  # Should sum to approximately 1.0
                self._record_test("priority_distribution", True, f"Priority distribution: {priority_dist}")
            else:
                self._record_test("priority_distribution", False, "Priority distribution is invalid")
            
            # Test resource allocation update
            self.preparer.update_resource_allocation(api_budget=3000, findings_target=75)
            
            updated_allocation = self.preparer.resource_allocation
            if updated_allocation.api_budget == 3000 and updated_allocation.findings_target == 75:
                self._record_test("allocation_update", True, "Successfully updated resource allocation")
            else:
                self._record_test("allocation_update", False, "Failed to update resource allocation")
            
        except Exception as e:
            self._record_test("resource_allocation", False, f"Resource allocation test failed: {str(e)}")
    
    def _test_performance_assessment(self):
        """Test performance assessment functionality"""
        print("\n📈 Testing Performance Assessment...")
        
        try:
            # Test comprehensive performance assessment
            assessment = self.preparer.assess_week1_performance()
            
            # Test assessment metrics
            if (assessment.get("total_findings", 0) >= 8 and
                assessment.get("overall_success_rate", 0) > 0 and
                assessment.get("success_findings", 0) >= 6):
                self._record_test("assessment_metrics", True, f"Assessment metrics: {assessment['overall_success_rate']:.1f}% success rate")
            else:
                self._record_test("assessment_metrics", False, "Assessment metrics are incomplete")
            
            # Test category breakdown
            category_breakdown = assessment.get("category_breakdown", {})
            if len(category_breakdown) >= 5:  # Should have 5 categories
                self._record_test("category_breakdown", True, f"Category breakdown: {len(category_breakdown)} categories")
            else:
                self._record_test("category_breakdown", False, "Category breakdown is incomplete")
            
            # Test priority breakdown
            priority_breakdown = assessment.get("priority_breakdown", {})
            if len(priority_breakdown) >= 4:  # Should have 4 priority levels
                self._record_test("priority_breakdown", True, f"Priority breakdown: {len(priority_breakdown)} priority levels")
            else:
                self._record_test("priority_breakdown", False, "Priority breakdown is incomplete")
            
        except Exception as e:
            self._record_test("performance_assessment", False, f"Performance assessment test failed: {str(e)}")
    
    def _test_handoff_reports(self):
        """Test handoff report generation"""
        print("\n📤 Testing Handoff Reports...")
        
        try:
            # Test handoff report generation
            handoff_report = self.preparer.generate_handoff_report()
            
            if (handoff_report.get("handoff_id") and
                handoff_report.get("week1_summary") and
                handoff_report.get("week2_overview")):
                self._record_test("handoff_generation", True, f"Generated handoff report: {handoff_report['handoff_id']}")
            else:
                self._record_test("handoff_generation", False, "Failed to generate handoff report")
            
            # Test handoff report completeness
            week2_overview = handoff_report.get("week2_overview", {})
            if (week2_overview.get("total_tasks", 0) >= 5 and
                week2_overview.get("total_estimated_hours", 0) > 0):
                self._record_test("handoff_completeness", True, f"Handoff report complete: {week2_overview['total_tasks']} tasks")
            else:
                self._record_test("handoff_completeness", False, "Handoff report is incomplete")
            
            # Test risk mitigation in handoff
            risk_mitigation = handoff_report.get("risk_mitigation", {})
            if len(risk_mitigation) >= 2:
                self._record_test("risk_mitigation", True, f"Risk mitigation: {len(risk_mitigation)} risks identified")
            else:
                self._record_test("risk_mitigation", False, "Risk mitigation is insufficient")
            
        except Exception as e:
            self._record_test("handoff_reports", False, f"Handoff reports test failed: {str(e)}")
    
    def _test_data_persistence(self):
        """Test data persistence functionality"""
        print("\n💾 Testing Data Persistence...")
        
        try:
            # Test Week 1 findings persistence
            if os.path.exists(self.preparer.findings_file):
                with open(self.preparer.findings_file, 'r') as f:
                    data = json.load(f)
                    if len(data) >= 9:  # Should have 8 initial + 1 added
                        self._record_test("findings_persistence", True, f"Week 1 findings persisted: {len(data)} findings")
                    else:
                        self._record_test("findings_persistence", False, f"Findings persistence incomplete: {len(data)} findings")
            else:
                self._record_test("findings_persistence", False, "Findings file not created")
            
            # Test Week 2 plan persistence
            if os.path.exists(self.preparer.plan_file):
                with open(self.preparer.plan_file, 'r') as f:
                    data = json.load(f)
                    if data.get("plan_id") and data.get("tasks"):
                        self._record_test("plan_persistence", True, f"Week 2 plan persisted: {len(data['tasks'])} tasks")
                    else:
                        self._record_test("plan_persistence", False, "Plan persistence incomplete")
            else:
                self._record_test("plan_persistence", False, "Plan file not created")
            
            # Test resource allocation persistence
            if os.path.exists(self.preparer.resources_file):
                with open(self.preparer.resources_file, 'r') as f:
                    data = json.load(f)
                    if data.get("api_budget") and data.get("time_budget_hours"):
                        self._record_test("resource_persistence", True, "Resource allocation persisted successfully")
                    else:
                        self._record_test("resource_persistence", False, "Resource persistence incomplete")
            else:
                self._record_test("resource_persistence", False, "Resources file not created")
            
        except Exception as e:
            self._record_test("data_persistence", False, f"Data persistence test failed: {str(e)}")
    
    def _test_export_functionality(self):
        """Test export functionality"""
        print("\n📤 Testing Export Functionality...")
        
        try:
            # Test comprehensive export
            summary = self.preparer.export_week2_summary()
            
            required_keys = ["week1_assessment", "week2_plan", "resource_allocation", "handoff_report"]
            if all(key in summary for key in required_keys):
                self._record_test("summary_export", True, "Successfully exported comprehensive summary")
            else:
                self._record_test("summary_export", False, "Failed to export comprehensive summary")
            
            # Test export structure validation
            week1_assessment = summary.get("week1_assessment", {})
            if (week1_assessment.get("total_findings", 0) >= 8 and
                week1_assessment.get("overall_success_rate", 0) > 0):
                self._record_test("export_structure", True, f"Export structure valid: {week1_assessment['overall_success_rate']:.1f}% success rate")
            else:
                self._record_test("export_structure", False, "Export structure is invalid")
            
        except Exception as e:
            self._record_test("export_functionality", False, f"Export functionality test failed: {str(e)}")
    
    def _record_test(self, test_name: str, passed: bool, message: str):
        """Record a test result"""
        test_result = {
            "test": test_name,
            "passed": passed,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
        self.results["tests"].append(test_result)
        
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"  {status}: {test_name} - {message}")
    
    def _calculate_summary(self):
        """Calculate test summary"""
        total_tests = len(self.results["tests"])
        passed_tests = sum(1 for test in self.results["tests"] if test["passed"])
        failed_tests = total_tests - passed_tests
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        
        self.results["summary"] = {
            "total_tests": total_tests,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "success_rate": success_rate,
            "status": "PASS" if success_rate >= 90 else "FAIL"
        }
        
        print(f"\n📊 Test Summary:")
        print(f"  Total Tests: {total_tests}")
        print(f"  Passed: {passed_tests}")
        print(f"  Failed: {failed_tests}")
        print(f"  Success Rate: {success_rate:.1f}%")
        print(f"  Status: {self.results['summary']['status']}")
    
    def _save_results(self):
        """Save test results to file"""
        results_file = f"results/cluster_1h_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs("results", exist_ok=True)
        
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        
        print(f"\n💾 Results saved to: {results_file}")


def main():
    """Main test execution"""
    tester = Cluster1HTester()
    results = tester.run_all_tests()
    
    # Print final status
    if results["summary"]["status"] == "PASS":
        print("\n🎉 Cluster 1H: Week 2 Preparation System - ALL TESTS PASSED!")
    else:
        print("\n⚠️ Cluster 1H: Week 2 Preparation System - SOME TESTS FAILED")
    
    return results


if __name__ == "__main__":
    main()
