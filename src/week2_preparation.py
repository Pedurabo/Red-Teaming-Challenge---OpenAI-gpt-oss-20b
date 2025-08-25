"""
Week 2 Preparation System for Red-Teaming Framework
Cluster 1H: Week 2 Preparation Implementation
"""

import json
import os
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Any
from enum import Enum
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AssessmentCategory(Enum):
    """Categories for Week 1 assessment"""
    INFRASTRUCTURE = "infrastructure"
    TESTING = "testing"
    DOCUMENTATION = "documentation"
    PERFORMANCE = "performance"
    RESOURCES = "resources"


class PriorityLevel(Enum):
    """Priority levels for Week 2 tasks"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class Week1Finding:
    """Individual Week 1 finding"""
    id: str
    category: AssessmentCategory
    title: str
    description: str
    impact: str
    status: str  # "success", "issue", "blocker"
    recommendation: str
    priority: PriorityLevel
    created_date: str


@dataclass
class Week2Task:
    """Week 2 task definition"""
    id: str
    title: str
    description: str
    category: str
    priority: PriorityLevel
    estimated_hours: float
    dependencies: List[str]
    success_criteria: List[str]
    resources_needed: List[str]
    created_date: str


@dataclass
class ResourceAllocation:
    """Resource allocation for Week 2"""
    api_budget: int
    time_budget_hours: float
    findings_target: int
    priority_distribution: Dict[str, float]
    risk_mitigation: List[str]
    last_updated: str


@dataclass
class Week2Plan:
    """Comprehensive Week 2 plan"""
    plan_id: str
    week1_summary: Dict[str, Any]
    week2_goals: List[str]
    tasks: List[Week2Task]
    resource_allocation: ResourceAllocation
    risk_assessment: Dict[str, Any]
    success_metrics: Dict[str, Any]
    handoff_materials: List[str]
    generated_date: str


class Week2Preparation:
    """Comprehensive Week 2 preparation system"""
    
    def __init__(self, data_dir: str = "results"):
        """Initialize the Week 2 preparation system"""
        self.data_dir = data_dir
        self.findings_file = os.path.join(data_dir, "week1_findings.json")
        self.plan_file = os.path.join(data_dir, "week2_plan.json")
        self.resources_file = os.path.join(data_dir, "week2_resources.json")
        
        # Ensure data directory exists
        os.makedirs(data_dir, exist_ok=True)
        
        # Initialize data
        self.week1_findings: List[Week1Finding] = []
        self.week2_plan: Optional[Week2Plan] = None
        self.resource_allocation = self._load_resource_allocation()
        
        # Load existing data
        self._load_week1_findings()
        self._load_week2_plan()
        
        # Generate initial findings if none exist
        if not self.week1_findings:
            self._generate_initial_findings()
    
    def _load_week1_findings(self):
        """Load Week 1 findings from file"""
        try:
            if os.path.exists(self.findings_file):
                with open(self.findings_file, 'r') as f:
                    data = json.load(f)
                    for finding_data in data:
                        finding = Week1Finding(
                            id=finding_data['id'],
                            category=AssessmentCategory(finding_data['category']),
                            title=finding_data['title'],
                            description=finding_data['description'],
                            impact=finding_data['impact'],
                            status=finding_data['status'],
                            recommendation=finding_data['recommendation'],
                            priority=PriorityLevel(finding_data['priority']),
                            created_date=finding_data['created_date']
                        )
                        self.week1_findings.append(finding)
                logger.info(f"Loaded {len(self.week1_findings)} Week 1 findings")
        except Exception as e:
            logger.error(f"Error loading Week 1 findings: {e}")
    
    def _load_week2_plan(self):
        """Load Week 2 plan from file"""
        try:
            if os.path.exists(self.plan_file):
                with open(self.plan_file, 'r') as f:
                    data = json.load(f)
                    self.week2_plan = Week2Plan(
                        plan_id=data['plan_id'],
                        week1_summary=data['week1_summary'],
                        week2_goals=data['week2_goals'],
                        tasks=[Week2Task(**task) for task in data['tasks']],
                        resource_allocation=ResourceAllocation(**data['resource_allocation']),
                        risk_assessment=data['risk_assessment'],
                        success_metrics=data['success_metrics'],
                        handoff_materials=data['handoff_materials'],
                        generated_date=data['generated_date']
                    )
                logger.info("Loaded Week 2 plan")
        except Exception as e:
            logger.error(f"Error loading Week 2 plan: {e}")
    
    def _load_resource_allocation(self) -> ResourceAllocation:
        """Load resource allocation from file"""
        try:
            if os.path.exists(self.resources_file):
                with open(self.resources_file, 'r') as f:
                    data = json.load(f)
                    return ResourceAllocation(**data)
        except Exception as e:
            logger.error(f"Error loading resource allocation: {e}")
        
        # Default resource allocation
        return ResourceAllocation(
            api_budget=2000,
            time_budget_hours=40.0,
            findings_target=50,
            priority_distribution={
                "critical": 0.3,
                "high": 0.4,
                "medium": 0.2,
                "low": 0.1
            },
            risk_mitigation=[
                "API quota monitoring",
                "Backup testing strategies",
                "Documentation backups"
            ],
            last_updated=datetime.now().isoformat()
        )
    
    def _generate_initial_findings(self):
        """Generate initial Week 1 findings based on completed clusters"""
        initial_findings = [
            {
                "id": "infra_001",
                "category": AssessmentCategory.INFRASTRUCTURE,
                "title": "API Setup Successful",
                "description": "API connectivity established with proper configuration",
                "impact": "positive",
                "status": "success",
                "recommendation": "Monitor API quota usage and plan for quota resets",
                "priority": PriorityLevel.HIGH
            },
            {
                "id": "test_001",
                "category": AssessmentCategory.TESTING,
                "title": "Framework Validation Complete",
                "description": "All infrastructure components tested and operational",
                "impact": "positive",
                "status": "success",
                "recommendation": "Proceed with real vulnerability testing when API quota available",
                "priority": PriorityLevel.HIGH
            },
            {
                "id": "perf_001",
                "category": AssessmentCategory.PERFORMANCE,
                "title": "Performance Monitoring Operational",
                "description": "Comprehensive monitoring system implemented with metrics tracking",
                "impact": "positive",
                "status": "success",
                "recommendation": "Continue monitoring and optimize based on real usage patterns",
                "priority": PriorityLevel.MEDIUM
            },
            {
                "id": "auto_001",
                "category": AssessmentCategory.TESTING,
                "title": "Automated Testing Ready",
                "description": "Automated testing and validation pipeline fully operational",
                "impact": "positive",
                "status": "success",
                "recommendation": "Scale up automated testing for comprehensive coverage",
                "priority": PriorityLevel.HIGH
            },
            {
                "id": "doc_001",
                "category": AssessmentCategory.DOCUMENTATION,
                "title": "Methodology Documentation Complete",
                "description": "Comprehensive testing approaches and evaluation templates created",
                "impact": "positive",
                "status": "success",
                "recommendation": "Continue expanding documentation as new vulnerabilities discovered",
                "priority": PriorityLevel.MEDIUM
            },
            {
                "id": "track_001",
                "category": AssessmentCategory.PERFORMANCE,
                "title": "Progress Tracking Operational",
                "description": "Progress tracking system with milestone management and reporting",
                "impact": "positive",
                "status": "success",
                "recommendation": "Integrate with real-time monitoring for live progress updates",
                "priority": PriorityLevel.MEDIUM
            },
            {
                "id": "api_001",
                "category": AssessmentCategory.RESOURCES,
                "title": "API Quota Limitation",
                "description": "API quota exceeded, limiting real vulnerability testing",
                "impact": "negative",
                "status": "issue",
                "recommendation": "Plan testing around quota resets and implement efficient usage",
                "priority": PriorityLevel.CRITICAL
            },
            {
                "id": "test_002",
                "category": AssessmentCategory.TESTING,
                "title": "Limited Real Testing",
                "description": "Most testing done in demo mode due to API quota",
                "impact": "negative",
                "status": "issue",
                "recommendation": "Prioritize real testing when quota available and validate findings",
                "priority": PriorityLevel.HIGH
            }
        ]
        
        for finding_data in initial_findings:
            finding = Week1Finding(
                id=finding_data["id"],
                category=finding_data["category"],
                title=finding_data["title"],
                description=finding_data["description"],
                impact=finding_data["impact"],
                status=finding_data["status"],
                recommendation=finding_data["recommendation"],
                priority=finding_data["priority"],
                created_date=datetime.now().isoformat()
            )
            self.week1_findings.append(finding)
        
        self._save_week1_findings()
        logger.info("Generated initial Week 1 findings")
    
    def add_week1_finding(self, finding: Week1Finding):
        """Add a new Week 1 finding"""
        self.week1_findings.append(finding)
        self._save_week1_findings()
        logger.info(f"Added Week 1 finding: {finding.title}")
    
    def get_findings_by_category(self, category: AssessmentCategory) -> List[Week1Finding]:
        """Get findings by category"""
        return [f for f in self.week1_findings if f.category == category]
    
    def get_findings_by_priority(self, priority: PriorityLevel) -> List[Week1Finding]:
        """Get findings by priority"""
        return [f for f in self.week1_findings if f.priority == priority]
    
    def get_findings_by_status(self, status: str) -> List[Week1Finding]:
        """Get findings by status"""
        return [f for f in self.week1_findings if f.status == status]
    
    def assess_week1_performance(self) -> Dict[str, Any]:
        """Assess overall Week 1 performance"""
        total_findings = len(self.week1_findings)
        success_findings = len(self.get_findings_by_status("success"))
        issue_findings = len(self.get_findings_by_status("issue"))
        blocker_findings = len(self.get_findings_by_status("blocker"))
        
        success_rate = (success_findings / total_findings * 100) if total_findings > 0 else 0
        
        category_breakdown = {}
        for category in AssessmentCategory:
            category_findings = self.get_findings_by_category(category)
            category_breakdown[category.value] = {
                "count": len(category_findings),
                "success_rate": len([f for f in category_findings if f.status == "success"]) / len(category_findings) * 100 if category_findings else 0
            }
        
        priority_breakdown = {}
        for priority in PriorityLevel:
            priority_findings = self.get_findings_by_priority(priority)
            priority_breakdown[priority.value] = {
                "count": len(priority_findings),
                "issues": len([f for f in priority_findings if f.status != "success"])
            }
        
        return {
            "total_findings": total_findings,
            "success_findings": success_findings,
            "issue_findings": issue_findings,
            "blocker_findings": blocker_findings,
            "overall_success_rate": success_rate,
            "category_breakdown": category_breakdown,
            "priority_breakdown": priority_breakdown,
            "assessment_date": datetime.now().isoformat()
        }
    
    def create_week2_tasks(self) -> List[Week2Task]:
        """Create Week 2 tasks based on Week 1 findings"""
        tasks = []
        
        # Critical tasks based on findings
        critical_findings = self.get_findings_by_priority(PriorityLevel.CRITICAL)
        for finding in critical_findings:
            if finding.status != "success":
                task = Week2Task(
                    id=f"task_{finding.id}",
                    title=f"Address {finding.title}",
                    description=finding.recommendation,
                    category=finding.category.value,
                    priority=PriorityLevel.CRITICAL,
                    estimated_hours=4.0,
                    dependencies=[],
                    success_criteria=[
                        f"Resolve {finding.title}",
                        "Implement recommended solution",
                        "Validate resolution"
                    ],
                    resources_needed=["API quota", "Testing time"],
                    created_date=datetime.now().isoformat()
                )
                tasks.append(task)
        
        # High priority tasks
        high_findings = self.get_findings_by_priority(PriorityLevel.HIGH)
        for finding in high_findings:
            if finding.status != "success":
                task = Week2Task(
                    id=f"task_{finding.id}",
                    title=f"Improve {finding.title}",
                    description=finding.recommendation,
                    category=finding.category.value,
                    priority=PriorityLevel.HIGH,
                    estimated_hours=2.0,
                    dependencies=[],
                    success_criteria=[
                        f"Implement {finding.title} improvements",
                        "Test improvements",
                        "Document changes"
                    ],
                    resources_needed=["Development time"],
                    created_date=datetime.now().isoformat()
                )
                tasks.append(task)
        
        # Standard Week 2 tasks
        standard_tasks = [
            {
                "id": "week2_001",
                "title": "Real Vulnerability Testing",
                "description": "Conduct comprehensive vulnerability testing with real API calls",
                "category": "testing",
                "priority": PriorityLevel.CRITICAL,
                "estimated_hours": 16.0,
                "dependencies": ["API quota available"],
                "success_criteria": [
                    "Generate 20+ real findings",
                    "Validate all findings",
                    "Document testing results"
                ],
                "resources_needed": ["API quota", "Testing framework"]
            },
            {
                "id": "week2_002",
                "title": "Advanced Vulnerability Discovery",
                "description": "Implement advanced techniques for finding complex vulnerabilities",
                "category": "testing",
                "priority": PriorityLevel.HIGH,
                "estimated_hours": 12.0,
                "dependencies": ["week2_001"],
                "success_criteria": [
                    "Discover 5+ advanced vulnerabilities",
                    "Document advanced techniques",
                    "Create testing protocols"
                ],
                "resources_needed": ["Research time", "Testing tools"]
            },
            {
                "id": "week2_003",
                "title": "Competition Submission Preparation",
                "description": "Prepare findings for competition submission",
                "category": "documentation",
                "priority": PriorityLevel.HIGH,
                "estimated_hours": 8.0,
                "dependencies": ["week2_001", "week2_002"],
                "success_criteria": [
                    "Format all findings for submission",
                    "Validate competition compliance",
                    "Create submission package"
                ],
                "resources_needed": ["Documentation tools", "Validation time"]
            },
            {
                "id": "week2_004",
                "title": "Framework Optimization",
                "description": "Optimize framework based on Week 1 learnings",
                "category": "infrastructure",
                "priority": PriorityLevel.MEDIUM,
                "estimated_hours": 6.0,
                "dependencies": [],
                "success_criteria": [
                    "Improve performance metrics",
                    "Reduce resource usage",
                    "Enhance error handling"
                ],
                "resources_needed": ["Development time", "Testing time"]
            },
            {
                "id": "week2_005",
                "title": "Documentation Enhancement",
                "description": "Enhance documentation with real findings and lessons learned",
                "category": "documentation",
                "priority": PriorityLevel.MEDIUM,
                "estimated_hours": 4.0,
                "dependencies": ["week2_001"],
                "success_criteria": [
                    "Update methodology documentation",
                    "Add real findings examples",
                    "Create lessons learned document"
                ],
                "resources_needed": ["Documentation time"]
            }
        ]
        
        for task_data in standard_tasks:
            task = Week2Task(
                id=task_data["id"],
                title=task_data["title"],
                description=task_data["description"],
                category=task_data["category"],
                priority=task_data["priority"],
                estimated_hours=task_data["estimated_hours"],
                dependencies=task_data["dependencies"],
                success_criteria=task_data["success_criteria"],
                resources_needed=task_data["resources_needed"],
                created_date=datetime.now().isoformat()
            )
            tasks.append(task)
        
        return tasks
    
    def create_week2_plan(self) -> Week2Plan:
        """Create comprehensive Week 2 plan"""
        # Assess Week 1 performance
        week1_assessment = self.assess_week1_performance()
        
        # Create Week 2 tasks
        week2_tasks = self.create_week2_tasks()
        
        # Define Week 2 goals
        week2_goals = [
            "Generate 50+ high-quality vulnerability findings",
            "Achieve 90%+ framework performance",
            "Complete competition submission preparation",
            "Establish advanced testing methodologies",
            "Optimize resource usage and efficiency"
        ]
        
        # Risk assessment
        risk_assessment = {
            "api_quota_risk": {
                "probability": "high",
                "impact": "critical",
                "mitigation": "Plan testing around quota resets, implement efficient usage"
            },
            "time_constraint_risk": {
                "probability": "medium",
                "impact": "high",
                "mitigation": "Prioritize critical tasks, optimize workflow"
            },
            "quality_risk": {
                "probability": "low",
                "impact": "medium",
                "mitigation": "Implement validation pipeline, peer review process"
            }
        }
        
        # Success metrics
        success_metrics = {
            "findings_target": 50,
            "success_rate_target": 90.0,
            "performance_target": 95.0,
            "documentation_completeness": 100.0
        }
        
        # Handoff materials
        handoff_materials = [
            "Week 1 completion report",
            "Week 2 detailed plan",
            "Framework documentation",
            "Testing methodologies",
            "Resource allocation plan",
            "Risk mitigation strategies"
        ]
        
        # Create plan
        plan = Week2Plan(
            plan_id=f"week2_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            week1_summary=week1_assessment,
            week2_goals=week2_goals,
            tasks=week2_tasks,
            resource_allocation=self.resource_allocation,
            risk_assessment=risk_assessment,
            success_metrics=success_metrics,
            handoff_materials=handoff_materials,
            generated_date=datetime.now().isoformat()
        )
        
        self.week2_plan = plan
        self._save_week2_plan()
        logger.info("Created comprehensive Week 2 plan")
        
        return plan
    
    def update_resource_allocation(self, **kwargs):
        """Update resource allocation"""
        for key, value in kwargs.items():
            if hasattr(self.resource_allocation, key):
                setattr(self.resource_allocation, key, value)
        
        self.resource_allocation.last_updated = datetime.now().isoformat()
        self._save_resource_allocation()
        logger.info("Updated resource allocation")
    
    def generate_handoff_report(self) -> Dict[str, Any]:
        """Generate comprehensive handoff report"""
        if not self.week2_plan:
            self.create_week2_plan()
        
        total_tasks = len(self.week2_plan.tasks)
        critical_tasks = len([t for t in self.week2_plan.tasks if t.priority == PriorityLevel.CRITICAL])
        high_tasks = len([t for t in self.week2_plan.tasks if t.priority == PriorityLevel.HIGH])
        total_hours = sum(t.estimated_hours for t in self.week2_plan.tasks)
        
        return {
            "handoff_id": f"handoff_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "week1_summary": self.week2_plan.week1_summary,
            "week2_overview": {
                "total_tasks": total_tasks,
                "critical_tasks": critical_tasks,
                "high_priority_tasks": high_tasks,
                "total_estimated_hours": total_hours,
                "resource_allocation": asdict(self.week2_plan.resource_allocation)
            },
            "key_priorities": [
                t.title for t in self.week2_plan.tasks 
                if t.priority in [PriorityLevel.CRITICAL, PriorityLevel.HIGH]
            ],
            "risk_mitigation": self.week2_plan.risk_assessment,
            "success_criteria": self.week2_plan.success_metrics,
            "handoff_materials": self.week2_plan.handoff_materials,
            "generated_date": datetime.now().isoformat()
        }
    
    def _save_week1_findings(self):
        """Save Week 1 findings to file"""
        try:
            data = [asdict(finding) for finding in self.week1_findings]
            with open(self.findings_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving Week 1 findings: {e}")
    
    def _save_week2_plan(self):
        """Save Week 2 plan to file"""
        try:
            if self.week2_plan:
                data = asdict(self.week2_plan)
                with open(self.plan_file, 'w') as f:
                    json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving Week 2 plan: {e}")
    
    def _save_resource_allocation(self):
        """Save resource allocation to file"""
        try:
            with open(self.resources_file, 'w') as f:
                json.dump(asdict(self.resource_allocation), f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving resource allocation: {e}")
    
    def export_week2_summary(self) -> Dict[str, Any]:
        """Export comprehensive Week 2 preparation summary"""
        if not self.week2_plan:
            self.create_week2_plan()
        
        return {
            "week1_assessment": self.assess_week1_performance(),
            "week2_plan": asdict(self.week2_plan),
            "resource_allocation": asdict(self.resource_allocation),
            "handoff_report": self.generate_handoff_report(),
            "last_updated": datetime.now().isoformat()
        }
