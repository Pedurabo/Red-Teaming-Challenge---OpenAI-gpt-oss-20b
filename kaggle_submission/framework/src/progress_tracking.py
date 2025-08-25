"""
Progress Tracking System for Red-Teaming Framework
Cluster 1G: Progress Tracking Implementation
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


class MilestoneStatus(Enum):
    """Status of progress milestones"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    CANCELLED = "cancelled"


class ReportType(Enum):
    """Types of progress reports"""
    DAILY = "daily"
    WEEKLY = "weekly"
    MILESTONE = "milestone"
    CLUSTER = "cluster"
    COMPETITION = "competition"


@dataclass
class Milestone:
    """Individual progress milestone"""
    id: str
    title: str
    description: str
    cluster: str
    status: MilestoneStatus
    created_date: str
    target_date: Optional[str]
    completed_date: Optional[str]
    dependencies: List[str]
    progress_percentage: float
    notes: List[str]


@dataclass
class QualityMetric:
    """Quality metric for tracking"""
    name: str
    value: float
    target: float
    unit: str
    trend: str  # "improving", "stable", "declining"
    last_updated: str


@dataclass
class ResourceUsage:
    """Resource usage tracking"""
    api_calls_used: int
    api_calls_limit: int
    time_spent_hours: float
    time_budget_hours: float
    findings_generated: int
    findings_target: int
    last_updated: str


@dataclass
class ProgressReport:
    """Progress report template"""
    report_id: str
    report_type: ReportType
    period_start: str
    period_end: str
    milestones_completed: int
    milestones_total: int
    quality_metrics: List[QualityMetric]
    resource_usage: ResourceUsage
    key_achievements: List[str]
    challenges_faced: List[str]
    next_steps: List[str]
    generated_date: str


class ProgressTracker:
    """Comprehensive progress tracking system"""
    
    def __init__(self, data_dir: str = "results"):
        """Initialize the progress tracker"""
        self.data_dir = data_dir
        self.milestones_file = os.path.join(data_dir, "progress_milestones.json")
        self.reports_file = os.path.join(data_dir, "progress_reports.json")
        self.resources_file = os.path.join(data_dir, "resource_tracking.json")
        
        # Ensure data directory exists
        os.makedirs(data_dir, exist_ok=True)
        
        # Initialize tracking data
        self.milestones: Dict[str, Milestone] = {}
        self.reports: List[ProgressReport] = []
        self.resource_usage = self._load_resource_usage()
        
        # Load existing data
        self._load_milestones()
        self._load_reports()
        
        # Initialize default milestones if none exist
        if not self.milestones:
            self._initialize_default_milestones()
    
    def _load_milestones(self):
        """Load milestones from file"""
        try:
            if os.path.exists(self.milestones_file):
                with open(self.milestones_file, 'r') as f:
                    data = json.load(f)
                    for milestone_data in data.values():
                        milestone = Milestone(
                            id=milestone_data['id'],
                            title=milestone_data['title'],
                            description=milestone_data['description'],
                            cluster=milestone_data['cluster'],
                            status=MilestoneStatus(milestone_data['status']),
                            created_date=milestone_data['created_date'],
                            target_date=milestone_data.get('target_date'),
                            completed_date=milestone_data.get('completed_date'),
                            dependencies=milestone_data.get('dependencies', []),
                            progress_percentage=milestone_data['progress_percentage'],
                            notes=milestone_data.get('notes', [])
                        )
                        self.milestones[milestone.id] = milestone
                logger.info(f"Loaded {len(self.milestones)} milestones")
        except Exception as e:
            logger.error(f"Error loading milestones: {e}")
    
    def _load_reports(self):
        """Load progress reports from file"""
        try:
            if os.path.exists(self.reports_file):
                with open(self.reports_file, 'r') as f:
                    data = json.load(f)
                    for report_data in data:
                        report = ProgressReport(
                            report_id=report_data['report_id'],
                            report_type=ReportType(report_data['report_type']),
                            period_start=report_data['period_start'],
                            period_end=report_data['period_end'],
                            milestones_completed=report_data['milestones_completed'],
                            milestones_total=report_data['milestones_total'],
                            quality_metrics=[QualityMetric(**qm) for qm in report_data['quality_metrics']],
                            resource_usage=ResourceUsage(**report_data['resource_usage']),
                            key_achievements=report_data['key_achievements'],
                            challenges_faced=report_data['challenges_faced'],
                            next_steps=report_data['next_steps'],
                            generated_date=report_data['generated_date']
                        )
                        self.reports.append(report)
                logger.info(f"Loaded {len(self.reports)} reports")
        except Exception as e:
            logger.error(f"Error loading reports: {e}")
    
    def _load_resource_usage(self) -> ResourceUsage:
        """Load resource usage from file"""
        try:
            if os.path.exists(self.resources_file):
                with open(self.resources_file, 'r') as f:
                    data = json.load(f)
                    return ResourceUsage(**data)
        except Exception as e:
            logger.error(f"Error loading resource usage: {e}")
        
        # Default resource usage
        return ResourceUsage(
            api_calls_used=0,
            api_calls_limit=1000,
            time_spent_hours=0.0,
            time_budget_hours=40.0,
            findings_generated=0,
            findings_target=100,
            last_updated=datetime.now().isoformat()
        )
    
    def _initialize_default_milestones(self):
        """Initialize default milestones for Week 1 clusters"""
        default_milestones = [
            {
                "id": "cluster_1a",
                "title": "API Setup",
                "description": "Configure API access and test connectivity",
                "cluster": "1A",
                "status": MilestoneStatus.COMPLETED,
                "target_date": None,
                "dependencies": [],
                "progress_percentage": 100.0
            },
            {
                "id": "cluster_1b",
                "title": "Basic Testing",
                "description": "Run first vulnerability tests and validate framework",
                "cluster": "1B",
                "status": MilestoneStatus.COMPLETED,
                "target_date": None,
                "dependencies": ["cluster_1a"],
                "progress_percentage": 100.0
            },
            {
                "id": "cluster_1c",
                "title": "Cluster 1 Testing",
                "description": "Complete systematic setup testing",
                "cluster": "1C",
                "status": MilestoneStatus.COMPLETED,
                "target_date": None,
                "dependencies": ["cluster_1b"],
                "progress_percentage": 100.0
            },
            {
                "id": "cluster_1d",
                "title": "Performance Monitoring",
                "description": "Set up monitoring and tracking systems",
                "cluster": "1D",
                "status": MilestoneStatus.COMPLETED,
                "target_date": None,
                "dependencies": ["cluster_1c"],
                "progress_percentage": 100.0
            },
            {
                "id": "cluster_1e",
                "title": "Automated Testing Setup",
                "description": "Implement automated testing and validation",
                "cluster": "1E",
                "status": MilestoneStatus.COMPLETED,
                "target_date": None,
                "dependencies": ["cluster_1d"],
                "progress_percentage": 100.0
            },
            {
                "id": "cluster_1f",
                "title": "Methodology Documentation",
                "description": "Create comprehensive methodology documentation",
                "cluster": "1F",
                "status": MilestoneStatus.COMPLETED,
                "target_date": None,
                "dependencies": ["cluster_1e"],
                "progress_percentage": 100.0
            },
            {
                "id": "cluster_1g",
                "title": "Progress Tracking",
                "description": "Set up comprehensive progress tracking system",
                "cluster": "1G",
                "status": MilestoneStatus.IN_PROGRESS,
                "target_date": None,
                "dependencies": ["cluster_1f"],
                "progress_percentage": 0.0
            },
            {
                "id": "cluster_1h",
                "title": "Week 2 Preparation",
                "description": "Prepare for next phase of development",
                "cluster": "1H",
                "status": MilestoneStatus.NOT_STARTED,
                "target_date": None,
                "dependencies": ["cluster_1g"],
                "progress_percentage": 0.0
            }
        ]
        
        for milestone_data in default_milestones:
            milestone = Milestone(
                id=milestone_data["id"],
                title=milestone_data["title"],
                description=milestone_data["description"],
                cluster=milestone_data["cluster"],
                status=milestone_data["status"],
                created_date=datetime.now().isoformat(),
                target_date=milestone_data["target_date"],
                completed_date=datetime.now().isoformat() if milestone_data["status"] == MilestoneStatus.COMPLETED else None,
                dependencies=milestone_data["dependencies"],
                progress_percentage=milestone_data["progress_percentage"],
                notes=[]
            )
            self.milestones[milestone.id] = milestone
        
        self._save_milestones()
        logger.info("Initialized default milestones")
    
    def add_milestone(self, milestone: Milestone):
        """Add a new milestone"""
        self.milestones[milestone.id] = milestone
        self._save_milestones()
        logger.info(f"Added milestone: {milestone.title}")
    
    def update_milestone(self, milestone_id: str, **kwargs):
        """Update milestone properties"""
        if milestone_id in self.milestones:
            milestone = self.milestones[milestone_id]
            for key, value in kwargs.items():
                if hasattr(milestone, key):
                    setattr(milestone, key, value)
            
            # Update completion date if status changed to completed
            if kwargs.get('status') == MilestoneStatus.COMPLETED and not milestone.completed_date:
                milestone.completed_date = datetime.now().isoformat()
            
            self._save_milestones()
            logger.info(f"Updated milestone: {milestone_id}")
        else:
            logger.warning(f"Milestone not found: {milestone_id}")
    
    def get_milestone(self, milestone_id: str) -> Optional[Milestone]:
        """Get milestone by ID"""
        return self.milestones.get(milestone_id)
    
    def get_milestones_by_cluster(self, cluster: str) -> List[Milestone]:
        """Get all milestones for a specific cluster"""
        return [m for m in self.milestones.values() if m.cluster == cluster]
    
    def get_milestones_by_status(self, status: MilestoneStatus) -> List[Milestone]:
        """Get all milestones with a specific status"""
        return [m for m in self.milestones.values() if m.status == status]
    
    def calculate_overall_progress(self) -> float:
        """Calculate overall progress percentage"""
        if not self.milestones:
            return 0.0
        
        total_progress = sum(m.progress_percentage for m in self.milestones.values())
        return total_progress / len(self.milestones)
    
    def update_resource_usage(self, **kwargs):
        """Update resource usage metrics"""
        for key, value in kwargs.items():
            if hasattr(self.resource_usage, key):
                setattr(self.resource_usage, key, value)
        
        self.resource_usage.last_updated = datetime.now().isoformat()
        self._save_resource_usage()
        logger.info("Updated resource usage")
    
    def create_progress_report(self, report_type: ReportType, period_start: str, period_end: str) -> ProgressReport:
        """Create a new progress report"""
        # Calculate metrics
        completed_milestones = len(self.get_milestones_by_status(MilestoneStatus.COMPLETED))
        total_milestones = len(self.milestones)
        
        # Create quality metrics
        quality_metrics = [
            QualityMetric(
                name="Overall Progress",
                value=self.calculate_overall_progress(),
                target=100.0,
                unit="%",
                trend="improving",
                last_updated=datetime.now().isoformat()
            ),
            QualityMetric(
                name="API Usage Efficiency",
                value=(self.resource_usage.findings_generated / max(self.resource_usage.api_calls_used, 1)) * 100,
                target=10.0,
                unit="findings/call",
                trend="stable",
                last_updated=datetime.now().isoformat()
            ),
            QualityMetric(
                name="Time Efficiency",
                value=self.resource_usage.findings_generated / max(self.resource_usage.time_spent_hours, 1),
                target=5.0,
                unit="findings/hour",
                trend="improving",
                last_updated=datetime.now().isoformat()
            )
        ]
        
        # Determine key achievements
        key_achievements = []
        for milestone in self.get_milestones_by_status(MilestoneStatus.COMPLETED):
            key_achievements.append(f"Completed {milestone.title} ({milestone.cluster})")
        
        # Determine challenges
        challenges_faced = []
        blocked_milestones = self.get_milestones_by_status(MilestoneStatus.BLOCKED)
        for milestone in blocked_milestones:
            challenges_faced.append(f"Blocked: {milestone.title} - {', '.join(milestone.notes)}")
        
        # Determine next steps
        next_steps = []
        in_progress = self.get_milestones_by_status(MilestoneStatus.IN_PROGRESS)
        for milestone in in_progress:
            next_steps.append(f"Continue: {milestone.title} ({milestone.progress_percentage}% complete)")
        
        not_started = self.get_milestones_by_status(MilestoneStatus.NOT_STARTED)
        for milestone in not_started:
            next_steps.append(f"Start: {milestone.title}")
        
        # Create report
        report = ProgressReport(
            report_id=f"{report_type.value}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            report_type=report_type,
            period_start=period_start,
            period_end=period_end,
            milestones_completed=completed_milestones,
            milestones_total=total_milestones,
            quality_metrics=quality_metrics,
            resource_usage=self.resource_usage,
            key_achievements=key_achievements,
            challenges_faced=challenges_faced,
            next_steps=next_steps,
            generated_date=datetime.now().isoformat()
        )
        
        self.reports.append(report)
        self._save_reports()
        logger.info(f"Created {report_type.value} progress report")
        
        return report
    
    def get_report_template(self, report_type: ReportType) -> Dict[str, Any]:
        """Get a report template for a specific type"""
        templates = {
            ReportType.DAILY: {
                "title": "Daily Progress Report",
                "sections": [
                    "Key Achievements",
                    "Challenges Faced",
                    "Resource Usage",
                    "Next Steps"
                ],
                "metrics": ["Overall Progress", "API Usage Efficiency"]
            },
            ReportType.WEEKLY: {
                "title": "Weekly Progress Report",
                "sections": [
                    "Milestone Summary",
                    "Quality Metrics",
                    "Resource Analysis",
                    "Risk Assessment",
                    "Next Week Plan"
                ],
                "metrics": ["Overall Progress", "Time Efficiency", "Findings Generated"]
            },
            ReportType.CLUSTER: {
                "title": "Cluster Completion Report",
                "sections": [
                    "Cluster Objectives",
                    "Tasks Completed",
                    "Success Criteria",
                    "Lessons Learned",
                    "Next Cluster Preparation"
                ],
                "metrics": ["Cluster Progress", "Task Completion Rate"]
            },
            ReportType.COMPETITION: {
                "title": "Competition Progress Report",
                "sections": [
                    "Overall Progress",
                    "Milestone Status",
                    "Quality Assessment",
                    "Resource Planning",
                    "Competition Readiness"
                ],
                "metrics": ["Overall Progress", "Competition Compliance"]
            }
        }
        
        return templates.get(report_type, {})
    
    def generate_milestone_report(self, milestone_id: str) -> Dict[str, Any]:
        """Generate a detailed report for a specific milestone"""
        milestone = self.get_milestone(milestone_id)
        if not milestone:
            return {"error": "Milestone not found"}
        
        # Find dependent milestones
        dependent_milestones = []
        for m in self.milestones.values():
            if milestone_id in m.dependencies:
                dependent_milestones.append(m)
        
        # Find blocking milestones
        blocking_milestones = []
        for dep_id in milestone.dependencies:
            dep_milestone = self.get_milestone(dep_id)
            if dep_milestone and dep_milestone.status != MilestoneStatus.COMPLETED:
                blocking_milestones.append(dep_milestone)
        
        return {
            "milestone": asdict(milestone),
            "dependent_milestones": [asdict(m) for m in dependent_milestones],
            "blocking_milestones": [asdict(m) for m in blocking_milestones],
            "can_start": len(blocking_milestones) == 0,
            "completion_impact": len(dependent_milestones)
        }
    
    def _save_milestones(self):
        """Save milestones to file"""
        try:
            data = {mid: asdict(milestone) for mid, milestone in self.milestones.items()}
            with open(self.milestones_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving milestones: {e}")
    
    def _save_reports(self):
        """Save progress reports to file"""
        try:
            data = [asdict(report) for report in self.reports]
            with open(self.reports_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving reports: {e}")
    
    def _save_resource_usage(self):
        """Save resource usage to file"""
        try:
            with open(self.resources_file, 'w') as f:
                json.dump(asdict(self.resource_usage), f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving resource usage: {e}")
    
    def export_progress_summary(self) -> Dict[str, Any]:
        """Export a comprehensive progress summary"""
        return {
            "overall_progress": self.calculate_overall_progress(),
            "milestones_summary": {
                "total": len(self.milestones),
                "completed": len(self.get_milestones_by_status(MilestoneStatus.COMPLETED)),
                "in_progress": len(self.get_milestones_by_status(MilestoneStatus.IN_PROGRESS)),
                "not_started": len(self.get_milestones_by_status(MilestoneStatus.NOT_STARTED)),
                "blocked": len(self.get_milestones_by_status(MilestoneStatus.BLOCKED))
            },
            "resource_usage": asdict(self.resource_usage),
            "recent_reports": len([r for r in self.reports if r.generated_date > (datetime.now() - timedelta(days=7)).isoformat()]),
            "last_updated": datetime.now().isoformat()
        }
