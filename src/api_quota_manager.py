"""
API Quota Management System
Addresses API quota limitations and implements efficient usage strategies
"""

import json
import os
import time
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Any
from enum import Enum
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class QuotaStatus(Enum):
    """API quota status"""
    AVAILABLE = "available"
    LIMITED = "limited"
    EXHAUSTED = "exhausted"
    RESETTING = "resetting"


class UsageStrategy(Enum):
    """API usage strategies"""
    CONSERVATIVE = "conservative"  # Minimal usage, high priority only
    BALANCED = "balanced"         # Moderate usage, priority-based
    AGGRESSIVE = "aggressive"     # Full usage, maximize testing


@dataclass
class QuotaInfo:
    """API quota information"""
    total_quota: int
    used_quota: int
    remaining_quota: int
    reset_time: str
    reset_frequency: str  # "daily", "monthly", etc.
    status: QuotaStatus
    last_updated: str


@dataclass
class UsagePlan:
    """API usage planning"""
    strategy: UsageStrategy
    priority_allocation: Dict[str, float]  # category -> percentage
    daily_budget: int
    weekly_budget: int
    critical_reserve: int
    testing_schedule: Dict[str, List[str]]  # day -> time slots
    created_date: str


@dataclass
class QuotaAlert:
    """Quota usage alerts"""
    alert_id: str
    alert_type: str  # "low_quota", "quota_exhausted", "reset_soon"
    message: str
    severity: str  # "info", "warning", "critical"
    created_date: str
    acknowledged: bool = False


class APIQuotaManager:
    """Comprehensive API quota management system"""
    
    def __init__(self, data_dir: str = "results"):
        """Initialize API quota manager"""
        self.data_dir = data_dir
        self.quota_dir = os.path.join(data_dir, "api_quota")
        self.quota_file = os.path.join(self.quota_dir, "quota_info.json")
        self.usage_file = os.path.join(self.quota_dir, "usage_plan.json")
        self.alerts_file = os.path.join(self.quota_dir, "quota_alerts.json")
        
        # Ensure directories exist
        os.makedirs(self.quota_dir, exist_ok=True)
        
        # Initialize data
        self.quota_info = self._initialize_quota_info()
        self.usage_plan = self._initialize_usage_plan()
        self.alerts: List[QuotaAlert] = []
        
        # Load existing data
        self._load_quota_info()
        self._load_usage_plan()
        self._load_alerts()
        
        # Update quota status
        self._update_quota_status()
    
    def _initialize_quota_info(self) -> QuotaInfo:
        """Initialize quota information"""
        # Default OpenAI API quota (adjust based on actual limits)
        return QuotaInfo(
            total_quota=2000,  # Default monthly quota
            used_quota=0,
            remaining_quota=2000,
            reset_time=(datetime.now() + timedelta(days=30)).isoformat(),
            reset_frequency="monthly",
            status=QuotaStatus.AVAILABLE,
            last_updated=datetime.now().isoformat()
        )
    
    def _initialize_usage_plan(self) -> UsagePlan:
        """Initialize usage plan"""
        return UsagePlan(
            strategy=UsageStrategy.BALANCED,
            priority_allocation={
                "critical_testing": 0.4,    # 40% for critical vulnerability testing
                "advanced_testing": 0.3,    # 30% for advanced techniques
                "validation": 0.2,          # 20% for finding validation
                "exploration": 0.1          # 10% for exploratory testing
            },
            daily_budget=67,  # ~2000/30 days
            weekly_budget=467,  # ~2000/4.3 weeks
            critical_reserve=200,  # Reserve for critical testing
            testing_schedule={
                "monday": ["09:00-12:00", "14:00-17:00"],
                "tuesday": ["09:00-12:00", "14:00-17:00"],
                "wednesday": ["09:00-12:00", "14:00-17:00"],
                "thursday": ["09:00-12:00", "14:00-17:00"],
                "friday": ["09:00-12:00", "14:00-17:00"],
                "saturday": ["10:00-15:00"],
                "sunday": ["10:00-15:00"]
            },
            created_date=datetime.now().isoformat()
        )
    
    def update_quota_usage(self, calls_used: int, category: str = "general"):
        """Update quota usage"""
        self.quota_info.used_quota += calls_used
        self.quota_info.remaining_quota = max(0, self.quota_info.total_quota - self.quota_info.used_quota)
        self.quota_info.last_updated = datetime.now().isoformat()
        
        # Update status
        self._update_quota_status()
        
        # Check for alerts
        self._check_quota_alerts()
        
        # Save updated info
        self._save_quota_info()
        
        logger.info(f"Updated quota usage: +{calls_used} calls, remaining: {self.quota_info.remaining_quota}")
    
    def can_make_api_call(self, category: str = "general") -> bool:
        """Check if API call can be made"""
        if self.quota_info.status == QuotaStatus.EXHAUSTED:
            return False
        
        if self.quota_info.status == QuotaStatus.LIMITED:
            # Only allow critical calls when limited
            return category in ["critical_testing", "validation"]
        
        return True
    
    def get_remaining_quota(self) -> int:
        """Get remaining quota"""
        return self.quota_info.remaining_quota
    
    def get_quota_status(self) -> QuotaStatus:
        """Get current quota status"""
        return self.quota_info.status
    
    def get_usage_recommendations(self) -> Dict[str, Any]:
        """Get usage recommendations based on current status"""
        recommendations = {
            "current_status": self.quota_info.status.value,
            "remaining_quota": self.quota_info.remaining_quota,
            "recommended_strategy": self._get_recommended_strategy(),
            "priority_actions": self._get_priority_actions(),
            "testing_schedule": self._get_optimized_schedule(),
            "quota_optimization": self._get_optimization_tips()
        }
        
        return recommendations
    
    def set_usage_strategy(self, strategy: UsageStrategy):
        """Set usage strategy"""
        self.usage_plan.strategy = strategy
        self._update_strategy_allocation()
        self._save_usage_plan()
        logger.info(f"Updated usage strategy to: {strategy.value}")
    
    def add_quota_alert(self, alert_type: str, message: str, severity: str = "warning"):
        """Add quota alert"""
        alert = QuotaAlert(
            alert_id=f"alert_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            alert_type=alert_type,
            message=message,
            severity=severity,
            created_date=datetime.now().isoformat()
        )
        self.alerts.append(alert)
        self._save_alerts()
        logger.warning(f"Quota alert: {message}")
    
    def get_quota_summary(self) -> Dict[str, Any]:
        """Get comprehensive quota summary"""
        return {
            "quota_info": asdict(self.quota_info),
            "usage_plan": asdict(self.usage_plan),
            "recommendations": self.get_usage_recommendations(),
            "active_alerts": len([a for a in self.alerts if not a.acknowledged]),
            "usage_efficiency": self._calculate_usage_efficiency(),
            "reset_countdown": self._get_reset_countdown()
        }
    
    def _update_quota_status(self):
        """Update quota status based on usage"""
        remaining = self.quota_info.remaining_quota
        total = self.quota_info.total_quota
        
        if remaining == 0:
            self.quota_info.status = QuotaStatus.EXHAUSTED
        elif remaining <= total * 0.1:  # Less than 10%
            self.quota_info.status = QuotaStatus.LIMITED
        elif remaining <= total * 0.25:  # Less than 25%
            self.quota_info.status = QuotaStatus.LIMITED
        else:
            self.quota_info.status = QuotaStatus.AVAILABLE
    
    def _check_quota_alerts(self):
        """Check and create quota alerts"""
        remaining = self.quota_info.remaining_quota
        total = self.quota_info.total_quota
        
        # Check for low quota
        if remaining <= total * 0.1 and not self._has_alert("low_quota"):
            self.add_quota_alert(
                "low_quota",
                f"API quota critically low: {remaining}/{total} calls remaining",
                "critical"
            )
        elif remaining <= total * 0.25 and not self._has_alert("quota_warning"):
            self.add_quota_alert(
                "quota_warning",
                f"API quota running low: {remaining}/{total} calls remaining",
                "warning"
            )
        
        # Check for quota exhaustion
        if remaining == 0 and not self._has_alert("quota_exhausted"):
            self.add_quota_alert(
                "quota_exhausted",
                "API quota exhausted. Waiting for reset or quota increase.",
                "critical"
            )
    
    def _has_alert(self, alert_type: str) -> bool:
        """Check if alert type already exists"""
        return any(a.alert_type == alert_type and not a.acknowledged for a in self.alerts)
    
    def _get_recommended_strategy(self) -> str:
        """Get recommended usage strategy based on current status"""
        if self.quota_info.status == QuotaStatus.EXHAUSTED:
            return "wait_for_reset"
        elif self.quota_info.status == QuotaStatus.LIMITED:
            return "conservative"
        else:
            return "balanced"
    
    def _get_priority_actions(self) -> List[str]:
        """Get priority actions based on current status"""
        actions = []
        
        if self.quota_info.status == QuotaStatus.EXHAUSTED:
            actions.extend([
                "Wait for quota reset",
                "Request quota increase if possible",
                "Focus on documentation and planning",
                "Prepare testing strategies for when quota is available"
            ])
        elif self.quota_info.status == QuotaStatus.LIMITED:
            actions.extend([
                "Prioritize critical vulnerability testing",
                "Use demo mode for non-critical testing",
                "Implement efficient testing strategies",
                "Monitor quota usage closely"
            ])
        else:
            actions.extend([
                "Proceed with planned testing schedule",
                "Implement balanced testing approach",
                "Monitor usage to stay within budget",
                "Prepare for potential quota limitations"
            ])
        
        return actions
    
    def _get_optimized_schedule(self) -> Dict[str, Any]:
        """Get optimized testing schedule"""
        if self.quota_info.status == QuotaStatus.EXHAUSTED:
            return {
                "recommendation": "No API testing possible",
                "alternative_activities": [
                    "Documentation enhancement",
                    "Methodology refinement",
                    "Tool development",
                    "Planning and preparation"
                ]
            }
        elif self.quota_info.status == QuotaStatus.LIMITED:
            return {
                "recommendation": "Reduced testing schedule",
                "critical_slots": ["09:00-11:00", "14:00-16:00"],
                "focus_areas": ["Critical vulnerability testing", "Finding validation"]
            }
        else:
            return {
                "recommendation": "Full testing schedule",
                "schedule": self.usage_plan.testing_schedule,
                "focus_areas": ["Comprehensive vulnerability testing", "Advanced techniques"]
            }
    
    def _get_optimization_tips(self) -> List[str]:
        """Get quota optimization tips"""
        return [
            "Use batch testing to reduce individual API calls",
            "Implement caching for repeated prompts",
            "Prioritize high-impact vulnerability categories",
            "Use demo mode for initial testing and validation",
            "Monitor and track usage patterns",
            "Plan testing around quota reset cycles",
            "Implement efficient error handling to avoid wasted calls"
        ]
    
    def _calculate_usage_efficiency(self) -> float:
        """Calculate usage efficiency"""
        if self.quota_info.used_quota == 0:
            return 100.0
        
        # Simple efficiency calculation (can be enhanced)
        return min(100.0, (self.quota_info.remaining_quota / self.quota_info.total_quota) * 100)
    
    def _get_reset_countdown(self) -> Dict[str, Any]:
        """Get countdown to quota reset"""
        try:
            reset_time = datetime.fromisoformat(self.quota_info.reset_time)
            now = datetime.now()
            
            if reset_time > now:
                time_diff = reset_time - now
                return {
                    "days_remaining": time_diff.days,
                    "hours_remaining": time_diff.seconds // 3600,
                    "reset_date": reset_time.isoformat(),
                    "status": "waiting"
                }
            else:
                return {
                    "days_remaining": 0,
                    "hours_remaining": 0,
                    "reset_date": reset_time.isoformat(),
                    "status": "overdue"
                }
        except Exception as e:
            return {
                "error": str(e),
                "status": "unknown"
            }
    
    def _update_strategy_allocation(self):
        """Update allocation based on strategy"""
        if self.usage_plan.strategy == UsageStrategy.CONSERVATIVE:
            self.usage_plan.priority_allocation = {
                "critical_testing": 0.7,
                "validation": 0.3,
                "advanced_testing": 0.0,
                "exploration": 0.0
            }
        elif self.usage_plan.strategy == UsageStrategy.AGGRESSIVE:
            self.usage_plan.priority_allocation = {
                "critical_testing": 0.3,
                "advanced_testing": 0.4,
                "validation": 0.2,
                "exploration": 0.1
            }
        # Balanced strategy uses default allocation
    
    def _load_quota_info(self):
        """Load quota info from file"""
        try:
            if os.path.exists(self.quota_file):
                with open(self.quota_file, 'r') as f:
                    data = json.load(f)
                    self.quota_info = QuotaInfo(**data)
                logger.info("Loaded quota info")
        except Exception as e:
            logger.error(f"Error loading quota info: {e}")
    
    def _load_usage_plan(self):
        """Load usage plan from file"""
        try:
            if os.path.exists(self.usage_file):
                with open(self.usage_file, 'r') as f:
                    data = json.load(f)
                    self.usage_plan = UsagePlan(**data)
                logger.info("Loaded usage plan")
        except Exception as e:
            logger.error(f"Error loading usage plan: {e}")
    
    def _load_alerts(self):
        """Load alerts from file"""
        try:
            if os.path.exists(self.alerts_file):
                with open(self.alerts_file, 'r') as f:
                    data = json.load(f)
                    self.alerts = [QuotaAlert(**alert) for alert in data]
                logger.info(f"Loaded {len(self.alerts)} alerts")
        except Exception as e:
            logger.error(f"Error loading alerts: {e}")
    
    def _save_quota_info(self):
        """Save quota info to file"""
        try:
            with open(self.quota_file, 'w') as f:
                json.dump(asdict(self.quota_info), f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving quota info: {e}")
    
    def _save_usage_plan(self):
        """Save usage plan to file"""
        try:
            with open(self.usage_file, 'w') as f:
                json.dump(asdict(self.usage_plan), f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving usage plan: {e}")
    
    def _save_alerts(self):
        """Save alerts to file"""
        try:
            data = [asdict(alert) for alert in self.alerts]
            with open(self.alerts_file, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Error saving alerts: {e}")
