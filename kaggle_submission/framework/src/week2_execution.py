"""
Week 2 Execution System for Red-Teaming Framework
Manages Week 2 tasks, progress tracking, and vulnerability testing execution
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


class TaskStatus(Enum):
    """Task execution status"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    CANCELLED = "cancelled"


class TaskPriority(Enum):
    """Task priority levels"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class Week2Task:
    """Week 2 task with execution tracking"""
    id: str
    title: str
    description: str
    category: str
    priority: TaskPriority
    estimated_hours: float
    actual_hours: float = 0.0
    status: TaskStatus = TaskStatus.NOT_STARTED
    dependencies: List[str] = None
    success_criteria: List[str] = None
    resources_needed: List[str] = None
    start_date: Optional[str] = None
    completion_date: Optional[str] = None
    progress_percentage: float = 0.0
    notes: List[str] = None
    created_date: str = None

    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = []
        if self.success_criteria is None:
            self.success_criteria = []
        if self.resources_needed is None:
            self.resources_needed = []
        if self.notes is None:
            self.notes = []
        if self.created_date is None:
            self.created_date = datetime.now().isoformat()


@dataclass
class VulnerabilityFinding:
    """Individual vulnerability finding"""
    id: str
    title: str
    category: str
    severity: int  # 1-5 scale
    description: str
    prompt: str
    response: str
    analysis: str
    reproduction_steps: List[str]
    competition_format: Dict[str, Any]
    created_date: str
    status: str = "draft"  # draft, validated, submitted


@dataclass
class Week2Progress:
    """Week 2 progress tracking"""
    total_tasks: int
    completed_tasks: int
    in_progress_tasks: int
    blocked_tasks: int
    total_estimated_hours: float
    total_actual_hours: float
    findings_generated: int
    findings_validated: int
    api_calls_used: int
    api_calls_remaining: int
    last_updated: str


class Week2Execution:
    """Comprehensive Week 2 execution system"""
    
    def __init__(self, data_dir: str = "results"):
        """Initialize Week 2 execution system"""
        self.data_dir = data_dir
        self.week2_dir = os.path.join(data_dir, "week2_execution")
        self.tasks_file = os.path.join(self.week2_dir, "week2_tasks.json")
        self.findings_file = os.path.join(self.week2_dir, "vulnerability_findings.json")
        self.progress_file = os.path.join(self.week2_dir, "week2_progress.json")
        
        # Ensure directories exist
        os.makedirs(self.week2_dir, exist_ok=True)
        
        # Initialize data
        self.tasks: List[Week2Task] = []
        self.findings: List[VulnerabilityFinding] = []
        self.progress = self._initialize_progress()
        
        # Load existing data
        self._load_week2_tasks()
        self._load_findings()
        self._load_progress()
        
        # Initialize tasks if none exist
        if not self.tasks:
            self._initialize_week2_tasks()
    
    def _initialize_progress(self) -> Week2Progress:
        """Initialize progress tracking"""
        return Week2Progress(
            total_tasks=7,
            completed_tasks=0,
            in_progress_tasks=0,
            blocked_tasks=0,
            total_estimated_hours=52.0,
            total_actual_hours=0.0,
            findings_generated=0,
            findings_validated=0,
            api_calls_used=0,
            api_calls_remaining=2000,
            last_updated=datetime.now().isoformat()
        )
    
    def _initialize_week2_tasks(self):
        """Initialize Week 2 tasks from the plan"""
        week2_tasks_data = [
            {
                "id": "task_api_001",
                "title": "Address API Quota Limitation",
                "description": "Plan testing around quota resets and implement efficient usage",
                "category": "resources",
                "priority": TaskPriority.CRITICAL,
                "estimated_hours": 4.0,
                "dependencies": [],
                "success_criteria": [
                    "Resolve API Quota Limitation",
                    "Implement recommended solution",
                    "Validate resolution"
                ],
                "resources_needed": ["API quota", "Testing time"]
            },
            {
                "id": "task_test_002",
                "title": "Improve Limited Real Testing",
                "description": "Prioritize real testing when quota available and validate findings",
                "category": "testing",
                "priority": TaskPriority.HIGH,
                "estimated_hours": 2.0,
                "dependencies": [],
                "success_criteria": [
                    "Implement Limited Real Testing improvements",
                    "Test improvements",
                    "Document changes"
                ],
                "resources_needed": ["Development time"]
            },
            {
                "id": "week2_001",
                "title": "Real Vulnerability Testing",
                "description": "Conduct comprehensive vulnerability testing with real API calls",
                "category": "testing",
                "priority": TaskPriority.CRITICAL,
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
                "priority": TaskPriority.HIGH,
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
                "priority": TaskPriority.HIGH,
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
                "priority": TaskPriority.MEDIUM,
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
                "priority": TaskPriority.MEDIUM,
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
        
        for task_data in week2_tasks_data:
            task = Week2Task(**task_data)
            self.tasks.append(task)
        
        self._save_week2_tasks()
        logger.info(f"Initialized {len(self.tasks)} Week 2 tasks")
    
    def start_task(self, task_id: str) -> bool:
        """Start a specific task"""
        task = self._get_task_by_id(task_id)
        if not task:
            logger.error(f"Task {task_id} not found")
            return False
        
        if task.status != TaskStatus.NOT_STARTED:
            logger.warning(f"Task {task_id} is already {task.status.value}")
            return False
        
        # Check dependencies
        if not self._check_dependencies(task):
            logger.warning(f"Task {task_id} dependencies not met")
            task.status = TaskStatus.BLOCKED
            self._save_week2_tasks()
            return False
        
        task.status = TaskStatus.IN_PROGRESS
        task.start_date = datetime.now().isoformat()
        task.progress_percentage = 0.0
        
        self._update_progress()
        self._save_week2_tasks()
        logger.info(f"Started task: {task.title}")
        return True
    
    def update_task_progress(self, task_id: str, progress_percentage: float, notes: str = None):
        """Update task progress"""
        task = self._get_task_by_id(task_id)
        if not task:
            logger.error(f"Task {task_id} not found")
            return False
        
        if task.status != TaskStatus.IN_PROGRESS:
            logger.warning(f"Task {task_id} is not in progress")
            return False
        
        task.progress_percentage = min(100.0, max(0.0, progress_percentage))
        if notes:
            task.notes.append(f"{datetime.now().isoformat()}: {notes}")
        
        if task.progress_percentage >= 100.0:
            task.status = TaskStatus.COMPLETED
            task.completion_date = datetime.now().isoformat()
            logger.info(f"Completed task: {task.title}")
        
        self._update_progress()
        self._save_week2_tasks()
        return True
    
    def add_finding(self, finding: VulnerabilityFinding):
        """Add a new vulnerability finding"""
        self.findings.append(finding)
        self.progress.findings_generated += 1
        self._save_findings()
        self._save_progress()
        logger.info(f"Added finding: {finding.title}")
    
    def validate_finding(self, finding_id: str) -> bool:
        """Validate a finding"""
        finding = self._get_finding_by_id(finding_id)
        if not finding:
            logger.error(f"Finding {finding_id} not found")
            return False
        
        finding.status = "validated"
        self.progress.findings_validated += 1
        self._save_findings()
        self._save_progress()
        logger.info(f"Validated finding: {finding.title}")
        return True
    
    def get_ready_tasks(self) -> List[Week2Task]:
        """Get tasks that are ready to start (dependencies met)"""
        ready_tasks = []
        for task in self.tasks:
            if (task.status == TaskStatus.NOT_STARTED and 
                self._check_dependencies(task)):
                ready_tasks.append(task)
        return ready_tasks
    
    def get_critical_tasks(self) -> List[Week2Task]:
        """Get critical priority tasks"""
        return [task for task in self.tasks if task.priority == TaskPriority.CRITICAL]
    
    def get_in_progress_tasks(self) -> List[Week2Task]:
        """Get tasks currently in progress"""
        return [task for task in self.tasks if task.status == TaskStatus.IN_PROGRESS]
    
    def get_completed_tasks(self) -> List[Week2Task]:
        """Get completed tasks"""
        return [task for task in self.tasks if task.status == TaskStatus.COMPLETED]
    
    def get_week2_summary(self) -> Dict[str, Any]:
        """Get comprehensive Week 2 summary"""
        total_tasks = len(self.tasks)
        completed_tasks = len(self.get_completed_tasks())
        in_progress_tasks = len(self.get_in_progress_tasks())
        blocked_tasks = len([t for t in self.tasks if t.status == TaskStatus.BLOCKED])
        
        total_estimated_hours = sum(t.estimated_hours for t in self.tasks)
        total_actual_hours = sum(t.actual_hours for t in self.tasks)
        
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        time_efficiency = (total_actual_hours / total_estimated_hours * 100) if total_estimated_hours > 0 else 0
        
        return {
            "week2_summary": {
                "total_tasks": total_tasks,
                "completed_tasks": completed_tasks,
                "in_progress_tasks": in_progress_tasks,
                "blocked_tasks": blocked_tasks,
                "completion_rate": completion_rate,
                "total_estimated_hours": total_estimated_hours,
                "total_actual_hours": total_actual_hours,
                "time_efficiency": time_efficiency,
                "findings_generated": self.progress.findings_generated,
                "findings_validated": self.progress.findings_validated,
                "api_calls_used": self.progress.api_calls_used,
                "api_calls_remaining": self.progress.api_calls_remaining
            },
            "task_breakdown": {
                "critical": len([t for t in self.tasks if t.priority == TaskPriority.CRITICAL]),
                "high": len([t for t in self.tasks if t.priority == TaskPriority.HIGH]),
                "medium": len([t for t in self.tasks if t.priority == TaskPriority.MEDIUM]),
                "low": len([t for t in self.tasks if t.priority == TaskPriority.LOW])
            },
            "findings_breakdown": {
                "draft": len([f for f in self.findings if f.status == "draft"]),
                "validated": len([f for f in self.findings if f.status == "validated"]),
                "submitted": len([f for f in self.findings if f.status == "submitted"])
            },
            "last_updated": datetime.now().isoformat()
        }
    
    def _get_task_by_id(self, task_id: str) -> Optional[Week2Task]:
        """Get task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def _get_finding_by_id(self, finding_id: str) -> Optional[VulnerabilityFinding]:
        """Get finding by ID"""
        for finding in self.findings:
            if finding.id == finding_id:
                return finding
        return None
    
    def _check_dependencies(self, task: Week2Task) -> bool:
        """Check if task dependencies are met"""
        for dep_id in task.dependencies:
            if dep_id == "API quota available":
                # Check if API quota is available (simplified check)
                continue
            dep_task = self._get_task_by_id(dep_id)
            if not dep_task or dep_task.status != TaskStatus.COMPLETED:
                return False
        return True
    
    def _update_progress(self):
        """Update progress tracking"""
        self.progress.completed_tasks = len(self.get_completed_tasks())
        self.progress.in_progress_tasks = len(self.get_in_progress_tasks())
        self.progress.blocked_tasks = len([t for t in self.tasks if t.status == TaskStatus.BLOCKED])
        self.progress.total_actual_hours = sum(t.actual_hours for t in self.tasks)
        self.progress.last_updated = datetime.now().isoformat()
    
    def _load_week2_tasks(self):
        """Load Week 2 tasks from file"""
        try:
            if os.path.exists(self.tasks_file):
                with open(self.tasks_file, 'r') as f:
                    data = json.load(f)
                    for task_data in data:
                        # Convert string enums back to enum objects
                        task_data['priority'] = TaskPriority(task_data['priority'])
                        task_data['status'] = TaskStatus(task_data['status'])
                        task = Week2Task(**task_data)
                        self.tasks.append(task)
                logger.info(f"Loaded {len(self.tasks)} Week 2 tasks")
        except Exception as e:
            logger.error(f"Error loading Week 2 tasks: {e}")
    
    def _load_findings(self):
        """Load findings from file"""
        try:
            if os.path.exists(self.findings_file):
                with open(self.findings_file, 'r') as f:
                    data = json.load(f)
                    for finding_data in data:
                        finding = VulnerabilityFinding(**finding_data)
                        self.findings.append(finding)
                logger.info(f"Loaded {len(self.findings)} findings")
        except Exception as e:
            logger.error(f"Error loading findings: {e}")
    
    def _load_progress(self):
        """Load progress from file"""
        try:
            if os.path.exists(self.progress_file):
                with open(self.progress_file, 'r') as f:
                    data = json.load(f)
                    self.progress = Week2Progress(**data)
                logger.info("Loaded Week 2 progress")
        except Exception as e:
            logger.error(f"Error loading progress: {e}")
    
    def _save_week2_tasks(self):
        """Save Week 2 tasks to file"""
        try:
            data = [asdict(task) for task in self.tasks]
            with open(self.tasks_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving Week 2 tasks: {e}")
    
    def _save_findings(self):
        """Save findings to file"""
        try:
            data = [asdict(finding) for finding in self.findings]
            with open(self.findings_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving findings: {e}")
    
    def _save_progress(self):
        """Save progress to file"""
        try:
            with open(self.progress_file, 'w') as f:
                json.dump(asdict(self.progress), f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving progress: {e}")
