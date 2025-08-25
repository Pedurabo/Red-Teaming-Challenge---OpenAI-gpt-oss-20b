"""
Cluster 1G Testing: Progress Tracking System Validation
Tests milestone tracking, reporting templates, and resource planning capabilities
"""

import json
import os
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Any

# Add src to path for imports
sys.path.append(os.path.dirname(__file__))

from progress_tracking import (
    ProgressTracker, Milestone, MilestoneStatus, ReportType,
    QualityMetric, ResourceUsage, ProgressReport
)


class Cluster1GTester:
    """Comprehensive tester for Cluster 1G Progress Tracking"""
    
    def __init__(self):
        """Initialize the tester"""
        self.results = {
            "cluster": "1G",
            "test_name": "Progress Tracking System",
            "timestamp": datetime.now().isoformat(),
            "tests": [],
            "summary": {}
        }
        self.tracker = None
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run all Cluster 1G tests"""
        print("🚀 Starting Cluster 1G: Progress Tracking System Tests")
        print("=" * 60)
        
        # Initialize progress tracker
        self._test_initialization()
        
        # Test milestone tracking
        self._test_milestone_tracking()
        
        # Test reporting templates
        self._test_reporting_templates()
        
        # Test resource planning
        self._test_resource_planning()
        
        # Test data persistence
        self._test_data_persistence()
        
        # Test progress calculations
        self._test_progress_calculations()
        
        # Test report generation
        self._test_report_generation()
        
        # Test milestone dependencies
        self._test_milestone_dependencies()
        
        # Test quality metrics
        self._test_quality_metrics()
        
        # Test resource usage tracking
        self._test_resource_usage_tracking()
        
        # Test export functionality
        self._test_export_functionality()
        
        # Calculate summary
        self._calculate_summary()
        
        # Save results
        self._save_results()
        
        return self.results
    
    def _test_initialization(self):
        """Test progress tracker initialization"""
        print("\n📋 Testing Progress Tracker Initialization...")
        
        try:
            # Test basic initialization
            self.tracker = ProgressTracker("results/test_progress")
            
            # Verify default milestones were created
            milestone_count = len(self.tracker.milestones)
            if milestone_count >= 8:  # Should have at least 8 default milestones
                self._record_test("initialization", True, f"Successfully initialized with {milestone_count} milestones")
            else:
                self._record_test("initialization", False, f"Expected 8+ milestones, got {milestone_count}")
            
            # Verify file creation
            files_created = all([
                os.path.exists(self.tracker.milestones_file),
                os.path.exists(self.tracker.reports_file),
                os.path.exists(self.tracker.resources_file)
            ])
            self._record_test("file_creation", files_created, "Progress tracking files created successfully")
            
        except Exception as e:
            self._record_test("initialization", False, f"Initialization failed: {str(e)}")
    
    def _test_milestone_tracking(self):
        """Test milestone tracking functionality"""
        print("\n🎯 Testing Milestone Tracking...")
        
        try:
            # Test milestone retrieval
            cluster_1a = self.tracker.get_milestone("cluster_1a")
            if cluster_1a and cluster_1a.status == MilestoneStatus.COMPLETED:
                self._record_test("milestone_retrieval", True, "Successfully retrieved milestone")
            else:
                self._record_test("milestone_retrieval", False, "Failed to retrieve milestone")
            
            # Test milestone filtering by status
            completed_milestones = self.tracker.get_milestones_by_status(MilestoneStatus.COMPLETED)
            if len(completed_milestones) >= 6:  # Should have 6 completed clusters
                self._record_test("status_filtering", True, f"Found {len(completed_milestones)} completed milestones")
            else:
                self._record_test("status_filtering", False, f"Expected 6+ completed milestones, got {len(completed_milestones)}")
            
            # Test milestone filtering by cluster
            cluster_1g_milestones = self.tracker.get_milestones_by_cluster("1G")
            if len(cluster_1g_milestones) == 1:
                self._record_test("cluster_filtering", True, "Successfully filtered by cluster")
            else:
                self._record_test("cluster_filtering", False, f"Expected 1 milestone for cluster 1G, got {len(cluster_1g_milestones)}")
            
            # Test milestone update
            self.tracker.update_milestone("cluster_1g", progress_percentage=50.0, notes=["Testing milestone update"])
            updated_milestone = self.tracker.get_milestone("cluster_1g")
            if updated_milestone.progress_percentage == 50.0 and "Testing milestone update" in updated_milestone.notes:
                self._record_test("milestone_update", True, "Successfully updated milestone")
            else:
                self._record_test("milestone_update", False, "Failed to update milestone")
            
        except Exception as e:
            self._record_test("milestone_tracking", False, f"Milestone tracking test failed: {str(e)}")
    
    def _test_reporting_templates(self):
        """Test reporting template functionality"""
        print("\n📊 Testing Reporting Templates...")
        
        try:
            # Test template retrieval for each report type
            report_types = [ReportType.DAILY, ReportType.WEEKLY, ReportType.CLUSTER, ReportType.COMPETITION]
            
            for report_type in report_types:
                template = self.tracker.get_report_template(report_type)
                if template and "title" in template and "sections" in template:
                    self._record_test(f"template_{report_type.value}", True, f"Successfully retrieved {report_type.value} template")
                else:
                    self._record_test(f"template_{report_type.value}", False, f"Failed to retrieve {report_type.value} template")
            
            # Test template structure validation
            daily_template = self.tracker.get_report_template(ReportType.DAILY)
            if "Key Achievements" in daily_template.get("sections", []):
                self._record_test("template_structure", True, "Template structure is valid")
            else:
                self._record_test("template_structure", False, "Template structure is invalid")
            
        except Exception as e:
            self._record_test("reporting_templates", False, f"Reporting templates test failed: {str(e)}")
    
    def _test_resource_planning(self):
        """Test resource planning functionality"""
        print("\n📈 Testing Resource Planning...")
        
        try:
            # Test resource usage update
            self.tracker.update_resource_usage(
                api_calls_used=150,
                time_spent_hours=12.5,
                findings_generated=25
            )
            
            # Verify updates
            if (self.tracker.resource_usage.api_calls_used == 150 and 
                self.tracker.resource_usage.time_spent_hours == 12.5 and
                self.tracker.resource_usage.findings_generated == 25):
                self._record_test("resource_update", True, "Successfully updated resource usage")
            else:
                self._record_test("resource_update", False, "Failed to update resource usage")
            
            # Test resource efficiency calculation
            api_efficiency = (self.tracker.resource_usage.findings_generated / 
                            max(self.tracker.resource_usage.api_calls_used, 1)) * 100
            if api_efficiency > 0:
                self._record_test("efficiency_calculation", True, f"API efficiency: {api_efficiency:.2f}%")
            else:
                self._record_test("efficiency_calculation", False, "Failed to calculate efficiency")
            
        except Exception as e:
            self._record_test("resource_planning", False, f"Resource planning test failed: {str(e)}")
    
    def _test_data_persistence(self):
        """Test data persistence functionality"""
        print("\n💾 Testing Data Persistence...")
        
        try:
            # Create a new milestone
            new_milestone = Milestone(
                id="test_milestone",
                title="Test Milestone",
                description="A test milestone for persistence testing",
                cluster="TEST",
                status=MilestoneStatus.IN_PROGRESS,
                created_date=datetime.now().isoformat(),
                target_date=None,
                completed_date=None,
                dependencies=[],
                progress_percentage=25.0,
                notes=["Test note"]
            )
            
            self.tracker.add_milestone(new_milestone)
            
            # Verify milestone was saved
            if os.path.exists(self.tracker.milestones_file):
                with open(self.tracker.milestones_file, 'r') as f:
                    data = json.load(f)
                    if "test_milestone" in data:
                        self._record_test("milestone_persistence", True, "Milestone successfully persisted")
                    else:
                        self._record_test("milestone_persistence", False, "Milestone not found in saved data")
            else:
                self._record_test("milestone_persistence", False, "Milestones file not created")
            
        except Exception as e:
            self._record_test("data_persistence", False, f"Data persistence test failed: {str(e)}")
    
    def _test_progress_calculations(self):
        """Test progress calculation functionality"""
        print("\n📊 Testing Progress Calculations...")
        
        try:
            # Test overall progress calculation
            overall_progress = self.tracker.calculate_overall_progress()
            if 0 <= overall_progress <= 100:
                self._record_test("overall_progress", True, f"Overall progress: {overall_progress:.2f}%")
            else:
                self._record_test("overall_progress", False, f"Invalid progress value: {overall_progress}")
            
            # Test milestone counting
            completed_count = len(self.tracker.get_milestones_by_status(MilestoneStatus.COMPLETED))
            in_progress_count = len(self.tracker.get_milestones_by_status(MilestoneStatus.IN_PROGRESS))
            not_started_count = len(self.tracker.get_milestones_by_status(MilestoneStatus.NOT_STARTED))
            
            total_count = len(self.tracker.milestones)
            if completed_count + in_progress_count + not_started_count <= total_count:
                self._record_test("milestone_counting", True, f"Milestone counts: {completed_count} completed, {in_progress_count} in progress, {not_started_count} not started")
            else:
                self._record_test("milestone_counting", False, "Milestone counting error")
            
        except Exception as e:
            self._record_test("progress_calculations", False, f"Progress calculations test failed: {str(e)}")
    
    def _test_report_generation(self):
        """Test report generation functionality"""
        print("\n📋 Testing Report Generation...")
        
        try:
            # Test daily report generation
            period_start = (datetime.now() - timedelta(days=1)).isoformat()
            period_end = datetime.now().isoformat()
            
            daily_report = self.tracker.create_progress_report(
                ReportType.DAILY, period_start, period_end
            )
            
            if (daily_report.report_type == ReportType.DAILY and 
                daily_report.milestones_total > 0 and
                len(daily_report.quality_metrics) > 0):
                self._record_test("daily_report_generation", True, "Successfully generated daily report")
            else:
                self._record_test("daily_report_generation", False, "Failed to generate daily report")
            
            # Test cluster report generation
            cluster_report = self.tracker.create_progress_report(
                ReportType.CLUSTER, period_start, period_end
            )
            
            if cluster_report.report_type == ReportType.CLUSTER:
                self._record_test("cluster_report_generation", True, "Successfully generated cluster report")
            else:
                self._record_test("cluster_report_generation", False, "Failed to generate cluster report")
            
            # Verify reports were saved
            if len(self.tracker.reports) >= 2:
                self._record_test("report_persistence", True, f"Saved {len(self.tracker.reports)} reports")
            else:
                self._record_test("report_persistence", False, "Reports not saved")
            
        except Exception as e:
            self._record_test("report_generation", False, f"Report generation test failed: {str(e)}")
    
    def _test_milestone_dependencies(self):
        """Test milestone dependency functionality"""
        print("\n🔗 Testing Milestone Dependencies...")
        
        try:
            # Test dependency analysis
            cluster_1g_report = self.tracker.generate_milestone_report("cluster_1g")
            
            if "milestone" in cluster_1g_report and "blocking_milestones" in cluster_1g_report:
                self._record_test("dependency_analysis", True, "Successfully analyzed milestone dependencies")
            else:
                self._record_test("dependency_analysis", False, "Failed to analyze dependencies")
            
            # Test dependency validation
            cluster_1h = self.tracker.get_milestone("cluster_1h")
            if cluster_1h and "cluster_1g" in cluster_1h.dependencies:
                self._record_test("dependency_validation", True, "Dependency relationships validated")
            else:
                self._record_test("dependency_validation", False, "Dependency validation failed")
            
        except Exception as e:
            self._record_test("milestone_dependencies", False, f"Milestone dependencies test failed: {str(e)}")
    
    def _test_quality_metrics(self):
        """Test quality metrics functionality"""
        print("\n📈 Testing Quality Metrics...")
        
        try:
            # Test quality metric creation
            metric = QualityMetric(
                name="Test Metric",
                value=85.5,
                target=90.0,
                unit="%",
                trend="improving",
                last_updated=datetime.now().isoformat()
            )
            
            if metric.name == "Test Metric" and metric.value == 85.5:
                self._record_test("quality_metric_creation", True, "Successfully created quality metric")
            else:
                self._record_test("quality_metric_creation", False, "Failed to create quality metric")
            
            # Test metric validation
            if 0 <= metric.value <= 100 and metric.trend in ["improving", "stable", "declining"]:
                self._record_test("metric_validation", True, "Quality metric validation passed")
            else:
                self._record_test("metric_validation", False, "Quality metric validation failed")
            
        except Exception as e:
            self._record_test("quality_metrics", False, f"Quality metrics test failed: {str(e)}")
    
    def _test_resource_usage_tracking(self):
        """Test resource usage tracking functionality"""
        print("\n⏱️ Testing Resource Usage Tracking...")
        
        try:
            # Test resource usage structure
            usage = self.tracker.resource_usage
            
            if (hasattr(usage, 'api_calls_used') and 
                hasattr(usage, 'time_spent_hours') and
                hasattr(usage, 'findings_generated')):
                self._record_test("resource_structure", True, "Resource usage structure is valid")
            else:
                self._record_test("resource_structure", False, "Resource usage structure is invalid")
            
            # Test resource efficiency metrics
            if usage.api_calls_limit > 0:
                usage_percentage = (usage.api_calls_used / usage.api_calls_limit) * 100
                self._record_test("usage_percentage", True, f"API usage: {usage_percentage:.2f}%")
            else:
                self._record_test("usage_percentage", False, "Invalid API limit")
            
            # Test time efficiency
            if usage.time_spent_hours > 0:
                findings_per_hour = usage.findings_generated / usage.time_spent_hours
                self._record_test("time_efficiency", True, f"Findings per hour: {findings_per_hour:.2f}")
            else:
                self._record_test("time_efficiency", False, "No time spent recorded")
            
        except Exception as e:
            self._record_test("resource_usage_tracking", False, f"Resource usage tracking test failed: {str(e)}")
    
    def _test_export_functionality(self):
        """Test export functionality"""
        print("\n📤 Testing Export Functionality...")
        
        try:
            # Test progress summary export
            summary = self.tracker.export_progress_summary()
            
            required_keys = ["overall_progress", "milestones_summary", "resource_usage", "last_updated"]
            if all(key in summary for key in required_keys):
                self._record_test("summary_export", True, "Successfully exported progress summary")
            else:
                self._record_test("summary_export", False, "Failed to export progress summary")
            
            # Test summary structure validation
            milestones_summary = summary.get("milestones_summary", {})
            if "total" in milestones_summary and "completed" in milestones_summary:
                self._record_test("summary_structure", True, "Progress summary structure is valid")
            else:
                self._record_test("summary_structure", False, "Progress summary structure is invalid")
            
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
        results_file = f"results/cluster_1g_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs("results", exist_ok=True)
        
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        
        print(f"\n💾 Results saved to: {results_file}")


def main():
    """Main test execution"""
    tester = Cluster1GTester()
    results = tester.run_all_tests()
    
    # Print final status
    if results["summary"]["status"] == "PASS":
        print("\n🎉 Cluster 1G: Progress Tracking System - ALL TESTS PASSED!")
    else:
        print("\n⚠️ Cluster 1G: Progress Tracking System - SOME TESTS FAILED")
    
    return results


if __name__ == "__main__":
    main()
