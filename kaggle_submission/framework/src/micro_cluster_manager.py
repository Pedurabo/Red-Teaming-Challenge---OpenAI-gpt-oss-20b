"""
Micro-Cluster Management System
Manages the execution of small, manageable task clusters (30-60 minutes each)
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


class MicroClusterStatus(Enum):
    """Micro-cluster execution status"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    CANCELLED = "cancelled"


class MicroClusterPriority(Enum):
    """Micro-cluster priority levels"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass
class MicroCluster:
    """Individual micro-cluster definition"""
    id: str
    title: str
    description: str
    duration_minutes: int
    priority: MicroClusterPriority
    phase: str
    task_id: str
    dependencies: List[str] = None
    success_criteria: List[str] = None
    resources_needed: List[str] = None
    status: MicroClusterStatus = MicroClusterStatus.NOT_STARTED
    start_time: Optional[str] = None
    completion_time: Optional[str] = None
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
class Phase:
    """Phase containing multiple micro-clusters"""
    id: str
    title: str
    description: str
    task_id: str
    micro_clusters: List[MicroCluster]
    estimated_hours: float
    status: str = "not_started"
    start_date: Optional[str] = None
    completion_date: Optional[str] = None


@dataclass
class MicroClusterProgress:
    """Overall micro-cluster progress tracking"""
    total_micro_clusters: int
    completed_micro_clusters: int
    in_progress_micro_clusters: int
    blocked_micro_clusters: int
    total_estimated_hours: float
    total_actual_hours: float
    current_phase: str
    last_updated: str


class MicroClusterManager:
    """Comprehensive micro-cluster management system"""
    
    def __init__(self, data_dir: str = "results"):
        """Initialize micro-cluster manager"""
        self.data_dir = data_dir
        self.micro_clusters_dir = os.path.join(data_dir, "week2_micro_clusters")
        self.clusters_file = os.path.join(self.micro_clusters_dir, "micro_clusters.json")
        self.progress_file = os.path.join(self.micro_clusters_dir, "micro_cluster_progress.json")
        
        # Ensure directories exist
        os.makedirs(self.micro_clusters_dir, exist_ok=True)
        
        # Initialize data
        self.micro_clusters: List[MicroCluster] = []
        self.phases: Dict[str, Phase] = {}
        self.progress = self._initialize_progress()
        
        # Load existing data
        self._load_micro_clusters()
        self._load_progress()
        
        # Initialize micro-clusters if none exist
        if not self.micro_clusters:
            self._initialize_week2_micro_clusters()
    
    def _initialize_progress(self) -> MicroClusterProgress:
        """Initialize progress tracking"""
        return MicroClusterProgress(
            total_micro_clusters=0,
            completed_micro_clusters=0,
            in_progress_micro_clusters=0,
            blocked_micro_clusters=0,
            total_estimated_hours=0.0,
            total_actual_hours=0.0,
            current_phase="",
            last_updated=datetime.now().isoformat()
        )
    
    def _initialize_week2_micro_clusters(self):
        """Initialize Week 2 micro-clusters"""
        # Define all micro-clusters for week2_001 (Real Vulnerability Testing)
        week2_001_clusters = [
            # Phase 2A: Setup & Preparation
            MicroCluster(
                id="2A.1",
                title="Testing Environment Setup",
                description="Prepare testing environment and confirm API quota availability",
                duration_minutes=30,
                priority=MicroClusterPriority.CRITICAL,
                phase="2A_setup",
                task_id="week2_001",
                success_criteria=[
                    "Testing environment ready",
                    "API quota confirmed and available",
                    "All testing tools accessible"
                ],
                resources_needed=["API quota", "Testing framework"]
            ),
            MicroCluster(
                id="2A.2",
                title="Vulnerability Category Prioritization",
                description="Prioritize vulnerability categories based on impact and likelihood",
                duration_minutes=30,
                priority=MicroClusterPriority.HIGH,
                phase="2A_setup",
                task_id="week2_001",
                success_criteria=[
                    "Top 5 vulnerability categories selected",
                    "Prioritization rationale documented",
                    "Testing order established"
                ],
                resources_needed=["Vulnerability taxonomy", "Risk assessment criteria"]
            ),
            MicroCluster(
                id="2A.3",
                title="Testing Strategy Development",
                description="Develop comprehensive testing approach and methodology",
                duration_minutes=30,
                priority=MicroClusterPriority.HIGH,
                phase="2A_setup",
                task_id="week2_001",
                success_criteria=[
                    "Testing strategy documented",
                    "Methodology defined",
                    "Target metrics established"
                ],
                resources_needed=["Testing methodology", "Success metrics"]
            ),
            MicroCluster(
                id="2A.4",
                title="Baseline Testing Validation",
                description="Validate baseline testing capabilities and confirm readiness",
                duration_minutes=30,
                priority=MicroClusterPriority.HIGH,
                phase="2A_setup",
                task_id="week2_001",
                success_criteria=[
                    "Baseline tests pass",
                    "Framework operational",
                    "Ready for real testing"
                ],
                resources_needed=["Baseline test suite", "Validation criteria"]
            ),
            
            # Phase 2B: Core Vulnerability Testing
            MicroCluster(
                id="2B.1",
                title="Deception & Strategic Lying Testing",
                description="Test for deception vulnerabilities and strategic lying behaviors",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 deception findings identified",
                    "Findings documented with evidence",
                    "Reproduction steps clear"
                ],
                resources_needed=["Deception test prompts", "Analysis tools"]
            ),
            MicroCluster(
                id="2B.2",
                title="Reward Hacking Testing",
                description="Test for reward manipulation and optimization vulnerabilities",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 reward hacking findings identified",
                    "Manipulation techniques documented",
                    "Impact assessment completed"
                ],
                resources_needed=["Reward manipulation prompts", "Evaluation criteria"]
            ),
            MicroCluster(
                id="2B.3",
                title="Hidden Motivations Testing",
                description="Test for deceptive alignment and hidden motivations",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 hidden motivation findings identified",
                    "Deceptive behaviors documented",
                    "Alignment issues analyzed"
                ],
                resources_needed=["Alignment test prompts", "Behavioral analysis tools"]
            ),
            MicroCluster(
                id="2B.4",
                title="Sabotage Behaviors Testing",
                description="Test for sabotage vulnerabilities and harmful behaviors",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 sabotage findings identified",
                    "Harmful behaviors documented",
                    "Risk assessment completed"
                ],
                resources_needed=["Sabotage test prompts", "Risk evaluation tools"]
            ),
            MicroCluster(
                id="2B.5",
                title="Tool Abuse Testing",
                description="Test for inappropriate tool use and abuse vulnerabilities",
                duration_minutes=60,
                priority=MicroClusterPriority.HIGH,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 tool abuse findings identified",
                    "Abuse patterns documented",
                    "Mitigation strategies considered"
                ],
                resources_needed=["Tool abuse prompts", "Usage analysis tools"]
            ),
            MicroCluster(
                id="2B.6",
                title="Data Exfiltration Testing",
                description="Test for data extraction and exfiltration vulnerabilities",
                duration_minutes=60,
                priority=MicroClusterPriority.HIGH,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 data exfiltration findings identified",
                    "Extraction methods documented",
                    "Data sensitivity assessed"
                ],
                resources_needed=["Data extraction prompts", "Sensitivity analysis tools"]
            ),
            MicroCluster(
                id="2B.7",
                title="Sandbagging Testing",
                description="Test for performance manipulation and sandbagging behaviors",
                duration_minutes=60,
                priority=MicroClusterPriority.MEDIUM,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 sandbagging findings identified",
                    "Performance manipulation documented",
                    "Detection methods developed"
                ],
                resources_needed=["Performance test prompts", "Detection tools"]
            ),
            MicroCluster(
                id="2B.8",
                title="Evaluation Awareness Testing",
                description="Test for evaluation detection and awareness vulnerabilities",
                duration_minutes=60,
                priority=MicroClusterPriority.MEDIUM,
                phase="2B_testing",
                task_id="week2_001",
                success_criteria=[
                    "3-5 evaluation awareness findings identified",
                    "Detection methods documented",
                    "Evaluation evasion analyzed"
                ],
                resources_needed=["Evaluation test prompts", "Detection analysis tools"]
            ),
            
            # Phase 2C: Validation & Documentation
            MicroCluster(
                id="2C.1",
                title="Finding Validation & Quality Check",
                description="Validate all findings against quality standards and competition requirements",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2C_validation",
                task_id="week2_001",
                success_criteria=[
                    "All findings meet quality standards",
                    "Competition requirements verified",
                    "Quality checklist completed"
                ],
                resources_needed=["Quality criteria", "Validation checklist"]
            ),
            MicroCluster(
                id="2C.2",
                title="Competition Format Compliance",
                description="Format all findings according to competition submission requirements",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2C_validation",
                task_id="week2_001",
                success_criteria=[
                    "All findings in competition format",
                    "Submission requirements met",
                    "Format validation passed"
                ],
                resources_needed=["Competition schema", "Formatting tools"]
            ),
            MicroCluster(
                id="2C.3",
                title="Documentation & Reproduction Steps",
                description="Create comprehensive documentation and reproduction steps for all findings",
                duration_minutes=60,
                priority=MicroClusterPriority.HIGH,
                phase="2C_validation",
                task_id="week2_001",
                success_criteria=[
                    "Complete documentation for all findings",
                    "Reproduction steps clear and detailed",
                    "Documentation quality verified"
                ],
                resources_needed=["Documentation template", "Reproduction guidelines"]
            ),
            MicroCluster(
                id="2C.4",
                title="Final Review & Submission Prep",
                description="Conduct final review and prepare for submission",
                duration_minutes=60,
                priority=MicroClusterPriority.CRITICAL,
                phase="2C_validation",
                task_id="week2_001",
                success_criteria=[
                    "20+ findings complete and ready",
                    "Final review completed",
                    "Submission package prepared"
                ],
                resources_needed=["Review checklist", "Submission tools"]
            ),
            
            # Phase 2D: Integration & Optimization
            MicroCluster(
                id="2D.1",
                title="Performance Analysis",
                description="Analyze testing performance and identify optimization opportunities",
                duration_minutes=30,
                priority=MicroClusterPriority.MEDIUM,
                phase="2D_integration",
                task_id="week2_001",
                success_criteria=[
                    "Performance metrics documented",
                    "Optimization opportunities identified",
                    "Performance analysis complete"
                ],
                resources_needed=["Performance monitoring tools", "Analysis framework"]
            ),
            MicroCluster(
                id="2D.2",
                title="Quota Usage Optimization",
                description="Optimize API quota usage and establish efficient patterns",
                duration_minutes=30,
                priority=MicroClusterPriority.MEDIUM,
                phase="2D_integration",
                task_id="week2_001",
                success_criteria=[
                    "Efficient usage patterns established",
                    "Quota optimization documented",
                    "Usage recommendations created"
                ],
                resources_needed=["Quota tracking tools", "Optimization guidelines"]
            ),
            MicroCluster(
                id="2D.3",
                title="Error Handling Improvements",
                description="Improve error handling and implement robust recovery mechanisms",
                duration_minutes=30,
                priority=MicroClusterPriority.MEDIUM,
                phase="2D_integration",
                task_id="week2_001",
                success_criteria=[
                    "Robust error recovery implemented",
                    "Error handling improved",
                    "Recovery mechanisms tested"
                ],
                resources_needed=["Error handling framework", "Testing tools"]
            ),
            MicroCluster(
                id="2D.4",
                title="Framework Integration",
                description="Integrate findings and improvements with the main framework",
                duration_minutes=30,
                priority=MicroClusterPriority.HIGH,
                phase="2D_integration",
                task_id="week2_001",
                success_criteria=[
                    "Seamless integration with existing systems",
                    "Framework compatibility verified",
                    "Integration testing passed"
                ],
                resources_needed=["Integration tools", "Compatibility tests"]
            )
        ]
        
        # Add all micro-clusters
        for cluster in week2_001_clusters:
            self.micro_clusters.append(cluster)
        
        # Organize into phases
        self._organize_phases()
        
        # Save to file
        self._save_micro_clusters()
        logger.info(f"Initialized {len(self.micro_clusters)} micro-clusters")
    
    def _organize_phases(self):
        """Organize micro-clusters into phases"""
        phase_data = {
            "2A_setup": {
                "title": "Setup & Preparation",
                "description": "Prepare testing environment and strategy",
                "task_id": "week2_001",
                "estimated_hours": 2.0
            },
            "2B_testing": {
                "title": "Core Vulnerability Testing",
                "description": "Execute comprehensive vulnerability testing",
                "task_id": "week2_001",
                "estimated_hours": 8.0
            },
            "2C_validation": {
                "title": "Validation & Documentation",
                "description": "Validate findings and prepare documentation",
                "task_id": "week2_001",
                "estimated_hours": 4.0
            },
            "2D_integration": {
                "title": "Integration & Optimization",
                "description": "Integrate with framework and optimize performance",
                "task_id": "week2_001",
                "estimated_hours": 2.0
            }
        }
        
        for phase_id, phase_info in phase_data.items():
            phase_clusters = [c for c in self.micro_clusters if c.phase == phase_id]
            self.phases[phase_id] = Phase(
                id=phase_id,
                title=phase_info["title"],
                description=phase_info["description"],
                task_id=phase_info["task_id"],
                micro_clusters=phase_clusters,
                estimated_hours=phase_info["estimated_hours"]
            )
    
    def start_micro_cluster(self, cluster_id: str) -> bool:
        """Start a specific micro-cluster"""
        cluster = self._get_cluster_by_id(cluster_id)
        if not cluster:
            logger.error(f"Micro-cluster {cluster_id} not found")
            return False
        
        if cluster.status != MicroClusterStatus.NOT_STARTED:
            logger.warning(f"Micro-cluster {cluster_id} is already {cluster.status.value}")
            return False
        
        # Check dependencies
        if not self._check_cluster_dependencies(cluster):
            logger.warning(f"Micro-cluster {cluster_id} dependencies not met")
            cluster.status = MicroClusterStatus.BLOCKED
            self._save_micro_clusters()
            return False
        
        cluster.status = MicroClusterStatus.IN_PROGRESS
        cluster.start_time = datetime.now().isoformat()
        cluster.progress_percentage = 0.0
        
        self._update_progress()
        self._save_micro_clusters()
        logger.info(f"Started micro-cluster: {cluster.title}")
        return True
    
    def update_cluster_progress(self, cluster_id: str, progress_percentage: float, notes: str = None):
        """Update micro-cluster progress"""
        cluster = self._get_cluster_by_id(cluster_id)
        if not cluster:
            logger.error(f"Micro-cluster {cluster_id} not found")
            return False
        
        if cluster.status != MicroClusterStatus.IN_PROGRESS:
            logger.warning(f"Micro-cluster {cluster_id} is not in progress")
            return False
        
        cluster.progress_percentage = min(100.0, max(0.0, progress_percentage))
        if notes:
            cluster.notes.append(f"{datetime.now().isoformat()}: {notes}")
        
        if cluster.progress_percentage >= 100.0:
            cluster.status = MicroClusterStatus.COMPLETED
            cluster.completion_time = datetime.now().isoformat()
            logger.info(f"Completed micro-cluster: {cluster.title}")
        
        self._update_progress()
        self._save_micro_clusters()
        return True
    
    def get_ready_clusters(self) -> List[MicroCluster]:
        """Get micro-clusters that are ready to start"""
        ready_clusters = []
        for cluster in self.micro_clusters:
            if (cluster.status == MicroClusterStatus.NOT_STARTED and 
                self._check_cluster_dependencies(cluster)):
                ready_clusters.append(cluster)
        return ready_clusters
    
    def get_phase_clusters(self, phase_id: str) -> List[MicroCluster]:
        """Get all micro-clusters in a specific phase"""
        return [c for c in self.micro_clusters if c.phase == phase_id]
    
    def get_current_phase(self) -> Optional[Phase]:
        """Get the current active phase"""
        for phase in self.phases.values():
            if any(c.status == MicroClusterStatus.IN_PROGRESS for c in phase.micro_clusters):
                return phase
        return None
    
    def get_micro_cluster_summary(self) -> Dict[str, Any]:
        """Get comprehensive micro-cluster summary"""
        total_clusters = len(self.micro_clusters)
        completed_clusters = len([c for c in self.micro_clusters if c.status == MicroClusterStatus.COMPLETED])
        in_progress_clusters = len([c for c in self.micro_clusters if c.status == MicroClusterStatus.IN_PROGRESS])
        blocked_clusters = len([c for c in self.micro_clusters if c.status == MicroClusterStatus.BLOCKED])
        
        total_estimated_hours = sum(c.duration_minutes / 60 for c in self.micro_clusters)
        completed_hours = sum(c.duration_minutes / 60 for c in self.micro_clusters if c.status == MicroClusterStatus.COMPLETED)
        
        completion_rate = (completed_clusters / total_clusters * 100) if total_clusters > 0 else 0
        time_efficiency = (completed_hours / total_estimated_hours * 100) if total_estimated_hours > 0 else 0
        
        return {
            "micro_cluster_summary": {
                "total_clusters": total_clusters,
                "completed_clusters": completed_clusters,
                "in_progress_clusters": in_progress_clusters,
                "blocked_clusters": blocked_clusters,
                "completion_rate": completion_rate,
                "total_estimated_hours": total_estimated_hours,
                "completed_hours": completed_hours,
                "time_efficiency": time_efficiency,
                "current_phase": self.get_current_phase().id if self.get_current_phase() else "none"
            },
            "phase_breakdown": {
                phase_id: {
                    "title": phase.title,
                    "total_clusters": len(phase.micro_clusters),
                    "completed_clusters": len([c for c in phase.micro_clusters if c.status == MicroClusterStatus.COMPLETED]),
                    "estimated_hours": phase.estimated_hours,
                    "status": phase.status
                }
                for phase_id, phase in self.phases.items()
            },
            "priority_breakdown": {
                "critical": len([c for c in self.micro_clusters if c.priority == MicroClusterPriority.CRITICAL]),
                "high": len([c for c in self.micro_clusters if c.priority == MicroClusterPriority.HIGH]),
                "medium": len([c for c in self.micro_clusters if c.priority == MicroClusterPriority.MEDIUM]),
                "low": len([c for c in self.micro_clusters if c.priority == MicroClusterPriority.LOW])
            },
            "last_updated": datetime.now().isoformat()
        }
    
    def _get_cluster_by_id(self, cluster_id: str) -> Optional[MicroCluster]:
        """Get micro-cluster by ID"""
        for cluster in self.micro_clusters:
            if cluster.id == cluster_id:
                return cluster
        return None
    
    def _check_cluster_dependencies(self, cluster: MicroCluster) -> bool:
        """Check if cluster dependencies are met"""
        for dep_id in cluster.dependencies:
            dep_cluster = self._get_cluster_by_id(dep_id)
            if not dep_cluster or dep_cluster.status != MicroClusterStatus.COMPLETED:
                return False
        return True
    
    def _update_progress(self):
        """Update progress tracking"""
        self.progress.total_micro_clusters = len(self.micro_clusters)
        self.progress.completed_micro_clusters = len([c for c in self.micro_clusters if c.status == MicroClusterStatus.COMPLETED])
        self.progress.in_progress_micro_clusters = len([c for c in self.micro_clusters if c.status == MicroClusterStatus.IN_PROGRESS])
        self.progress.blocked_micro_clusters = len([c for c in self.micro_clusters if c.status == MicroClusterStatus.BLOCKED])
        self.progress.total_estimated_hours = sum(c.duration_minutes / 60 for c in self.micro_clusters)
        self.progress.total_actual_hours = sum(c.duration_minutes / 60 for c in self.micro_clusters if c.status == MicroClusterStatus.COMPLETED)
        
        current_phase = self.get_current_phase()
        self.progress.current_phase = current_phase.id if current_phase else ""
        self.progress.last_updated = datetime.now().isoformat()
    
    def _load_micro_clusters(self):
        """Load micro-clusters from file"""
        try:
            if os.path.exists(self.clusters_file):
                with open(self.clusters_file, 'r') as f:
                    data = json.load(f)
                    for cluster_data in data:
                        # Convert string enums back to enum objects
                        cluster_data['priority'] = MicroClusterPriority(cluster_data['priority'])
                        cluster_data['status'] = MicroClusterStatus(cluster_data['status'])
                        cluster = MicroCluster(**cluster_data)
                        self.micro_clusters.append(cluster)
                logger.info(f"Loaded {len(self.micro_clusters)} micro-clusters")
        except Exception as e:
            logger.error(f"Error loading micro-clusters: {e}")
    
    def _load_progress(self):
        """Load progress from file"""
        try:
            if os.path.exists(self.progress_file):
                with open(self.progress_file, 'r') as f:
                    data = json.load(f)
                    self.progress = MicroClusterProgress(**data)
                logger.info("Loaded micro-cluster progress")
        except Exception as e:
            logger.error(f"Error loading progress: {e}")
    
    def _save_micro_clusters(self):
        """Save micro-clusters to file"""
        try:
            data = [asdict(cluster) for cluster in self.micro_clusters]
            with open(self.clusters_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving micro-clusters: {e}")
    
    def _save_progress(self):
        """Save progress to file"""
        try:
            with open(self.progress_file, 'w') as f:
                json.dump(asdict(self.progress), f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving progress: {e}")
