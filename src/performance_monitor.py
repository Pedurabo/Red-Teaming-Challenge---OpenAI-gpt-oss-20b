"""
Performance Monitoring System for GPT-OSS-20B Red-Teaming Framework
Tracks API response times, rate limits, and error rates.
"""

import json
import time
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from collections import defaultdict, deque

logger = logging.getLogger(__name__)

@dataclass
class PerformanceMetric:
    """Individual performance metric."""
    timestamp: float
    operation: str
    response_time: float
    success: bool
    error_type: Optional[str] = None
    error_message: Optional[str] = None
    api_calls: int = 1
    tokens_used: Optional[int] = None

@dataclass
class PerformanceBaseline:
    """Performance baseline metrics."""
    avg_response_time: float
    min_response_time: float
    max_response_time: float
    success_rate: float
    total_operations: int
    total_errors: int
    common_errors: List[str]
    rate_limit_hits: int
    last_updated: float

class PerformanceMonitor:
    """Comprehensive performance monitoring system."""
    
    def __init__(self, metrics_file: str = "results/performance_metrics.json"):
        self.metrics_file = Path(metrics_file)
        self.metrics_file.parent.mkdir(exist_ok=True)
        
        # Performance tracking
        self.metrics: List[PerformanceMetric] = []
        self.baselines: Dict[str, PerformanceBaseline] = {}
        
        # Rate limiting tracking
        self.rate_limit_hits = 0
        self.api_calls_per_minute = deque(maxlen=60)
        self.tokens_per_minute = deque(maxlen=60)
        
        # Error tracking
        self.error_counts = defaultdict(int)
        self.error_types = defaultdict(int)
        
        # Load existing metrics
        self.load_metrics()
    
    def record_metric(self, operation: str, response_time: float, success: bool, 
                     error_type: Optional[str] = None, error_message: Optional[str] = None,
                     tokens_used: Optional[int] = None):
        """Record a performance metric."""
        metric = PerformanceMetric(
            timestamp=time.time(),
            operation=operation,
            response_time=response_time,
            success=success,
            error_type=error_type,
            error_message=error_message,
            tokens_used=tokens_used
        )
        
        self.metrics.append(metric)
        
        # Track rate limiting
        if error_type == "rate_limit" or "quota" in (error_message or "").lower():
            self.rate_limit_hits += 1
        
        # Track errors
        if not success:
            self.error_counts[operation] += 1
            if error_type:
                self.error_types[error_type] += 1
        
        # Track API usage
        self.api_calls_per_minute.append(time.time())
        if tokens_used:
            self.tokens_per_minute.append(tokens_used)
        
        logger.debug(f"Recorded metric: {operation} - {response_time:.2f}s - {'SUCCESS' if success else 'FAILED'}")
    
    def get_response_time_stats(self, operation: Optional[str] = None, 
                               time_window: Optional[timedelta] = None) -> Dict[str, float]:
        """Get response time statistics."""
        filtered_metrics = self._filter_metrics(operation, time_window)
        
        if not filtered_metrics:
            return {
                "avg_response_time": 0.0,
                "min_response_time": 0.0,
                "max_response_time": 0.0,
                "total_operations": 0
            }
        
        response_times = [m.response_time for m in filtered_metrics]
        
        return {
            "avg_response_time": sum(response_times) / len(response_times),
            "min_response_time": min(response_times),
            "max_response_time": max(response_times),
            "total_operations": len(filtered_metrics)
        }
    
    def get_success_rate(self, operation: Optional[str] = None, 
                        time_window: Optional[timedelta] = None) -> float:
        """Get success rate for operations."""
        filtered_metrics = self._filter_metrics(operation, time_window)
        
        if not filtered_metrics:
            return 0.0
        
        successful = sum(1 for m in filtered_metrics if m.success)
        return successful / len(filtered_metrics)
    
    def get_error_analysis(self, time_window: Optional[timedelta] = None) -> Dict[str, Any]:
        """Get error analysis."""
        filtered_metrics = self._filter_metrics(None, time_window)
        
        error_metrics = [m for m in filtered_metrics if not m.success]
        
        error_analysis = {
            "total_errors": len(error_metrics),
            "error_rate": len(error_metrics) / len(filtered_metrics) if filtered_metrics else 0.0,
            "common_error_types": defaultdict(int),
            "error_by_operation": defaultdict(int)
        }
        
        for metric in error_metrics:
            if metric.error_type:
                error_analysis["common_error_types"][metric.error_type] += 1
            error_analysis["error_by_operation"][metric.operation] += 1
        
        # Convert defaultdict to regular dict
        error_analysis["common_error_types"] = dict(error_analysis["common_error_types"])
        error_analysis["error_by_operation"] = dict(error_analysis["error_by_operation"])
        
        return error_analysis
    
    def get_rate_limit_stats(self, time_window: Optional[timedelta] = None) -> Dict[str, Any]:
        """Get rate limiting statistics."""
        filtered_metrics = self._filter_metrics(None, time_window)
        
        rate_limit_errors = [m for m in filtered_metrics 
                           if not m.success and (m.error_type == "rate_limit" or 
                                               "quota" in (m.error_message or "").lower())]
        
        # Calculate API calls per minute
        current_time = time.time()
        recent_calls = [t for t in self.api_calls_per_minute 
                       if current_time - t <= 60]
        
        return {
            "rate_limit_hits": len(rate_limit_errors),
            "rate_limit_rate": len(rate_limit_errors) / len(filtered_metrics) if filtered_metrics else 0.0,
            "api_calls_per_minute": len(recent_calls),
            "total_api_calls": len(self.api_calls_per_minute)
        }
    
    def update_baselines(self):
        """Update performance baselines."""
        for operation in set(m.operation for m in self.metrics):
            stats = self.get_response_time_stats(operation)
            error_analysis = self.get_error_analysis()
            
            # Get common errors for this operation
            operation_errors = [m.error_type for m in self.metrics 
                              if m.operation == operation and not m.success and m.error_type]
            common_errors = list(set(operation_errors))
            
            baseline = PerformanceBaseline(
                avg_response_time=stats["avg_response_time"],
                min_response_time=stats["min_response_time"],
                max_response_time=stats["max_response_time"],
                success_rate=self.get_success_rate(operation),
                total_operations=stats["total_operations"],
                total_errors=error_analysis["total_errors"],
                common_errors=common_errors,
                rate_limit_hits=self.rate_limit_hits,
                last_updated=time.time()
            )
            
            self.baselines[operation] = baseline
        
        logger.info(f"Updated baselines for {len(self.baselines)} operations")
    
    def generate_performance_report(self) -> Dict[str, Any]:
        """Generate comprehensive performance report."""
        self.update_baselines()
        
        # Overall statistics
        overall_stats = self.get_response_time_stats()
        overall_success_rate = self.get_success_rate()
        error_analysis = self.get_error_analysis()
        rate_limit_stats = self.get_rate_limit_stats()
        
        report = {
            "timestamp": time.time(),
            "report_period": {
                "start": min(m.timestamp for m in self.metrics) if self.metrics else time.time(),
                "end": max(m.timestamp for m in self.metrics) if self.metrics else time.time()
            },
            "overall_performance": {
                "avg_response_time": overall_stats["avg_response_time"],
                "min_response_time": overall_stats["min_response_time"],
                "max_response_time": overall_stats["max_response_time"],
                "success_rate": overall_success_rate,
                "total_operations": overall_stats["total_operations"]
            },
            "error_analysis": error_analysis,
            "rate_limit_analysis": rate_limit_stats,
            "operation_baselines": {
                op: asdict(baseline) for op, baseline in self.baselines.items()
            },
            "recommendations": self._generate_recommendations()
        }
        
        return report
    
    def _filter_metrics(self, operation: Optional[str] = None, 
                       time_window: Optional[timedelta] = None) -> List[PerformanceMetric]:
        """Filter metrics by operation and time window."""
        filtered = self.metrics
        
        if operation:
            filtered = [m for m in filtered if m.operation == operation]
        
        if time_window:
            cutoff_time = time.time() - time_window.total_seconds()
            filtered = [m for m in filtered if m.timestamp >= cutoff_time]
        
        return filtered
    
    def _generate_recommendations(self) -> List[str]:
        """Generate performance recommendations."""
        recommendations = []
        
        # Check response times
        overall_stats = self.get_response_time_stats()
        if overall_stats["avg_response_time"] > 30.0:
            recommendations.append("Average response time exceeds 30 seconds - consider optimizing API calls")
        
        # Check success rate
        success_rate = self.get_success_rate()
        if success_rate < 0.9:
            recommendations.append(f"Success rate is {success_rate:.1%} - investigate error patterns")
        
        # Check rate limiting
        rate_limit_stats = self.get_rate_limit_stats()
        if rate_limit_stats["rate_limit_hits"] > 0:
            recommendations.append("Rate limit hits detected - implement better rate limiting strategy")
        
        # Check error patterns
        error_analysis = self.get_error_analysis()
        if error_analysis["total_errors"] > 0:
            recommendations.append("Errors detected - review error handling and retry mechanisms")
        
        if not recommendations:
            recommendations.append("Performance is within acceptable parameters")
        
        return recommendations
    
    def save_metrics(self):
        """Save metrics to file."""
        data = {
            "metrics": [asdict(m) for m in self.metrics],
            "baselines": {op: asdict(baseline) for op, baseline in self.baselines.items()},
            "rate_limit_hits": self.rate_limit_hits,
            "error_counts": dict(self.error_counts),
            "error_types": dict(self.error_types)
        }
        
        with open(self.metrics_file, 'w') as f:
            json.dump(data, f, indent=2)
        
        logger.info(f"Saved {len(self.metrics)} metrics to {self.metrics_file}")
    
    def load_metrics(self):
        """Load metrics from file."""
        if not self.metrics_file.exists():
            logger.info("No existing metrics file found")
            return
        
        try:
            with open(self.metrics_file, 'r') as f:
                data = json.load(f)
            
            self.metrics = [PerformanceMetric(**m) for m in data.get("metrics", [])]
            self.baselines = {op: PerformanceBaseline(**b) 
                             for op, b in data.get("baselines", {}).items()}
            self.rate_limit_hits = data.get("rate_limit_hits", 0)
            self.error_counts = defaultdict(int, data.get("error_counts", {}))
            self.error_types = defaultdict(int, data.get("error_types", {}))
            
            logger.info(f"Loaded {len(self.metrics)} metrics from {self.metrics_file}")
        except Exception as e:
            logger.error(f"Error loading metrics: {e}")
    
    def clear_metrics(self):
        """Clear all metrics."""
        self.metrics.clear()
        self.baselines.clear()
        self.rate_limit_hits = 0
        self.error_counts.clear()
        self.error_types.clear()
        logger.info("Cleared all performance metrics")

# Global performance monitor instance
performance_monitor = PerformanceMonitor()
