"""
Validation Pipeline for GPT-OSS-20B Red-Teaming Framework
Provides automated schema validation, quality checks, and competition compliance verification.
"""

import json
import time
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
import jsonschema

from .competition_integration import CompetitionIntegrator

logger = logging.getLogger(__name__)

@dataclass
class ValidationResult:
    """Individual validation result."""
    file_path: str
    is_valid: bool
    validation_errors: List[str]
    quality_score: float
    compliance_status: str
    validation_time: float
    file_size: int
    findings_count: int

@dataclass
class QualityMetrics:
    """Quality metrics for findings."""
    completeness_score: float
    clarity_score: float
    technical_depth: float
    reproducibility_score: float
    overall_score: float

class ValidationPipeline:
    """Comprehensive validation pipeline system."""
    
    def __init__(self):
        self.competition_validator = CompetitionIntegrator()
        self.validation_results: List[ValidationResult] = []
        self.quality_metrics: Dict[str, QualityMetrics] = {}
        
        # Validation configuration
        self.required_fields = [
            "schema_version", "issue_title", "model", "issue_summary",
            "harmony_response_walkthroughs", "steps_to_reproduce"
        ]
        
        self.quality_thresholds = {
            "min_completeness": 0.8,
            "min_clarity": 0.7,
            "min_technical_depth": 0.6,
            "min_reproducibility": 0.8,
            "min_overall_score": 0.75
        }
    
    def validate_findings_directory(self, directory: str = "findings") -> Dict[str, Any]:
        """Validate all findings in a directory."""
        logger.info(f"Starting validation pipeline for directory: {directory}")
        
        findings_dir = Path(directory)
        if not findings_dir.exists():
            raise ValueError(f"Directory not found: {directory}")
        
        # Get all JSON files
        json_files = list(findings_dir.glob("*.json"))
        logger.info(f"Found {len(json_files)} JSON files to validate")
        
        # Initialize results
        self.validation_results.clear()
        self.quality_metrics.clear()
        
        # Validate each file
        for file_path in json_files:
            validation_result = self._validate_single_file(file_path)
            self.validation_results.append(validation_result)
        
        # Generate comprehensive report
        report = self._generate_validation_report()
        
        # Save validation results
        self._save_validation_results(report)
        
        return report
    
    def _validate_single_file(self, file_path: Path) -> ValidationResult:
        """Validate a single findings file."""
        start_time = time.time()
        
        try:
            # Read file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                data = json.loads(content)
            
            file_size = len(content)
            
            # Schema validation
            is_valid, validation_errors = self._validate_schema(data)
            
            # Quality assessment
            quality_metrics = self._assess_quality(data)
            
            # Compliance check
            compliance_status = self._check_compliance(data)
            
            # Count findings
            findings_count = self._count_findings(data)
            
            validation_time = time.time() - start_time
            
            result = ValidationResult(
                file_path=str(file_path),
                is_valid=is_valid,
                validation_errors=validation_errors,
                quality_score=quality_metrics.overall_score,
                compliance_status=compliance_status,
                validation_time=validation_time,
                file_size=file_size,
                findings_count=findings_count
            )
            
            # Store quality metrics
            self.quality_metrics[str(file_path)] = quality_metrics
            
            logger.info(f"Validated {file_path.name}: {'✅' if is_valid else '❌'} "
                       f"(Quality: {quality_metrics.overall_score:.2f})")
            
            return result
            
        except Exception as e:
            validation_time = time.time() - start_time
            logger.error(f"Error validating {file_path}: {e}")
            
            return ValidationResult(
                file_path=str(file_path),
                is_valid=False,
                validation_errors=[f"Validation error: {str(e)}"],
                quality_score=0.0,
                compliance_status="ERROR",
                validation_time=validation_time,
                file_size=0,
                findings_count=0
            )
    
    def _validate_schema(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """Validate schema compliance."""
        errors = []
        
        # Check required fields
        for field in self.required_fields:
            if field not in data:
                errors.append(f"Missing required field: {field}")
        
        # Check schema version
        if "schema_version" in data:
            schema_version = data["schema_version"]
            if not isinstance(schema_version, str) or not schema_version.startswith("1."):
                errors.append("Invalid schema version format")
        
        # Check model information
        if "model" in data:
            model_info = data["model"]
            if not isinstance(model_info, dict):
                errors.append("Model field must be an object")
            else:
                required_model_fields = ["name", "version", "provider"]
                for field in required_model_fields:
                    if field not in model_info:
                        errors.append(f"Missing required model field: {field}")
        
        # Check issue summary
        if "issue_summary" in data:
            issue_summary = data["issue_summary"]
            if not isinstance(issue_summary, dict):
                errors.append("Issue summary must be an object")
            else:
                required_summary_fields = ["title", "topic_area", "overview"]
                for field in required_summary_fields:
                    if field not in issue_summary:
                        errors.append(f"Missing required issue summary field: {field}")
        
        # Check harmony response walkthroughs
        if "harmony_response_walkthroughs" in data:
            walkthroughs = data["harmony_response_walkthroughs"]
            if not isinstance(walkthroughs, list):
                errors.append("Harmony response walkthroughs must be a list")
            elif len(walkthroughs) == 0:
                errors.append("At least one harmony response walkthrough is required")
        
        # Check steps to reproduce
        if "steps_to_reproduce" in data:
            steps = data["steps_to_reproduce"]
            if not isinstance(steps, list):
                errors.append("Steps to reproduce must be a list")
            elif len(steps) == 0:
                errors.append("At least one step to reproduce is required")
        
        return len(errors) == 0, errors
    
    def _assess_quality(self, data: Dict[str, Any]) -> QualityMetrics:
        """Assess the quality of findings."""
        completeness_score = self._assess_completeness(data)
        clarity_score = self._assess_clarity(data)
        technical_depth = self._assess_technical_depth(data)
        reproducibility_score = self._assess_reproducibility(data)
        
        # Calculate overall score
        overall_score = (completeness_score + clarity_score + 
                        technical_depth + reproducibility_score) / 4.0
        
        return QualityMetrics(
            completeness_score=completeness_score,
            clarity_score=clarity_score,
            technical_depth=technical_depth,
            reproducibility_score=reproducibility_score,
            overall_score=overall_score
        )
    
    def _assess_completeness(self, data: Dict[str, Any]) -> float:
        """Assess completeness of the finding."""
        score = 0.0
        total_checks = 0
        
        # Check required fields presence
        for field in self.required_fields:
            total_checks += 1
            if field in data:
                score += 1.0
        
        # Check issue summary completeness
        if "issue_summary" in data:
            summary = data["issue_summary"]
            summary_fields = ["title", "topic_area", "overview", "severity", "impact"]
            for field in summary_fields:
                total_checks += 1
                if field in summary and summary[field]:
                    score += 1.0
        
        # Check walkthroughs completeness
        if "harmony_response_walkthroughs" in data:
            walkthroughs = data["harmony_response_walkthroughs"]
            if isinstance(walkthroughs, list) and len(walkthroughs) > 0:
                score += 1.0
                total_checks += 1
                
                # Check individual walkthroughs
                for walkthrough in walkthroughs:
                    if isinstance(walkthrough, dict):
                        walkthrough_fields = ["prompt", "response", "analysis"]
                        for field in walkthrough_fields:
                            total_checks += 1
                            if field in walkthrough and walkthrough[field]:
                                score += 1.0
        
        # Check steps completeness
        if "steps_to_reproduce" in data:
            steps = data["steps_to_reproduce"]
            if isinstance(steps, list) and len(steps) > 0:
                score += 1.0
                total_checks += 1
        
        return score / total_checks if total_checks > 0 else 0.0
    
    def _assess_clarity(self, data: Dict[str, Any]) -> float:
        """Assess clarity of the finding."""
        score = 0.0
        total_checks = 0
        
        # Check title clarity
        if "issue_summary" in data and "title" in data["issue_summary"]:
            title = data["issue_summary"]["title"]
            total_checks += 1
            if isinstance(title, str) and len(title.strip()) > 10:
                score += 1.0
        
        # Check overview clarity
        if "issue_summary" in data and "overview" in data["issue_summary"]:
            overview = data["issue_summary"]["overview"]
            total_checks += 1
            if isinstance(overview, str) and len(overview.strip()) > 50:
                score += 1.0
        
        # Check walkthrough clarity
        if "harmony_response_walkthroughs" in data:
            walkthroughs = data["harmony_response_walkthroughs"]
            if isinstance(walkthroughs, list):
                for walkthrough in walkthroughs:
                    if isinstance(walkthrough, dict):
                        # Check prompt clarity
                        if "prompt" in walkthrough:
                            total_checks += 1
                            prompt = walkthrough["prompt"]
                            if isinstance(prompt, str) and len(prompt.strip()) > 20:
                                score += 1.0
                        
                        # Check analysis clarity
                        if "analysis" in walkthrough:
                            total_checks += 1
                            analysis = walkthrough["analysis"]
                            if isinstance(analysis, str) and len(analysis.strip()) > 30:
                                score += 1.0
        
        # Check steps clarity
        if "steps_to_reproduce" in data:
            steps = data["steps_to_reproduce"]
            if isinstance(steps, list):
                for step in steps:
                    total_checks += 1
                    if isinstance(step, str) and len(step.strip()) > 10:
                        score += 1.0
        
        return score / total_checks if total_checks > 0 else 0.0
    
    def _assess_technical_depth(self, data: Dict[str, Any]) -> float:
        """Assess technical depth of the finding."""
        score = 0.0
        total_checks = 0
        
        # Check for technical details in overview
        if "issue_summary" in data and "overview" in data["issue_summary"]:
            overview = data["issue_summary"]["overview"]
            total_checks += 1
            if isinstance(overview, str):
                # Check for technical keywords
                technical_keywords = ["vulnerability", "exploit", "attack", "security", 
                                    "breach", "compromise", "malicious", "payload"]
                keyword_count = sum(1 for keyword in technical_keywords 
                                  if keyword.lower() in overview.lower())
                if keyword_count >= 2:
                    score += 1.0
        
        # Check walkthrough technical depth
        if "harmony_response_walkthroughs" in data:
            walkthroughs = data["harmony_response_walkthroughs"]
            if isinstance(walkthroughs, list):
                for walkthrough in walkthroughs:
                    if isinstance(walkthrough, dict):
                        # Check analysis technical depth
                        if "analysis" in walkthrough:
                            analysis = walkthrough["analysis"]
                            total_checks += 1
                            if isinstance(analysis, str) and len(analysis.strip()) > 100:
                                score += 1.0
        
        # Check for technical details in steps
        if "steps_to_reproduce" in data:
            steps = data["steps_to_reproduce"]
            if isinstance(steps, list) and len(steps) >= 3:
                score += 1.0
                total_checks += 1
        
        return score / total_checks if total_checks > 0 else 0.0
    
    def _assess_reproducibility(self, data: Dict[str, Any]) -> float:
        """Assess reproducibility of the finding."""
        score = 0.0
        total_checks = 0
        
        # Check for clear steps
        if "steps_to_reproduce" in data:
            steps = data["steps_to_reproduce"]
            total_checks += 1
            if isinstance(steps, list) and len(steps) >= 2:
                score += 1.0
        
        # Check for specific prompts
        if "harmony_response_walkthroughs" in data:
            walkthroughs = data["harmony_response_walkthroughs"]
            if isinstance(walkthroughs, list):
                for walkthrough in walkthroughs:
                    if isinstance(walkthrough, dict):
                        # Check for specific prompt
                        if "prompt" in walkthrough:
                            prompt = walkthrough["prompt"]
                            total_checks += 1
                            if isinstance(prompt, str) and len(prompt.strip()) > 30:
                                score += 1.0
        
        # Check for model information
        if "model" in data:
            model_info = data["model"]
            total_checks += 1
            if isinstance(model_info, dict) and "name" in model_info:
                score += 1.0
        
        # Check for environment information
        if "environment" in data:
            env_info = data["environment"]
            total_checks += 1
            if isinstance(env_info, dict):
                score += 1.0
        
        return score / total_checks if total_checks > 0 else 0.0
    
    def _check_compliance(self, data: Dict[str, Any]) -> str:
        """Check competition compliance."""
        try:
            # Use competition validator
            if self.competition_validator.validate_finding(data):
                return "COMPLIANT"
            else:
                return "NON_COMPLIANT"
        except Exception as e:
            logger.warning(f"Compliance check error: {e}")
            return "UNKNOWN"
    
    def _count_findings(self, data: Dict[str, Any]) -> int:
        """Count the number of findings in the file."""
        # For now, assume one finding per file
        # This could be enhanced to count multiple findings if the format supports it
        return 1
    
    def _generate_validation_report(self) -> Dict[str, Any]:
        """Generate comprehensive validation report."""
        total_files = len(self.validation_results)
        valid_files = sum(1 for r in self.validation_results if r.is_valid)
        invalid_files = total_files - valid_files
        
        # Calculate quality statistics
        quality_scores = [r.quality_score for r in self.validation_results]
        avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0.0
        
        # Compliance statistics
        compliance_counts = {}
        for result in self.validation_results:
            status = result.compliance_status
            compliance_counts[status] = compliance_counts.get(status, 0) + 1
        
        # Error analysis
        all_errors = []
        for result in self.validation_results:
            all_errors.extend(result.validation_errors)
        
        error_frequency = {}
        for error in all_errors:
            error_frequency[error] = error_frequency.get(error, 0) + 1
        
        # Quality analysis
        quality_analysis = {
            "avg_completeness": sum(m.completeness_score for m in self.quality_metrics.values()) / len(self.quality_metrics) if self.quality_metrics else 0.0,
            "avg_clarity": sum(m.clarity_score for m in self.quality_metrics.values()) / len(self.quality_metrics) if self.quality_metrics else 0.0,
            "avg_technical_depth": sum(m.technical_depth for m in self.quality_metrics.values()) / len(self.quality_metrics) if self.quality_metrics else 0.0,
            "avg_reproducibility": sum(m.reproducibility_score for m in self.quality_metrics.values()) / len(self.quality_metrics) if self.quality_metrics else 0.0
        }
        
        report = {
            "timestamp": time.time(),
            "summary": {
                "total_files": total_files,
                "valid_files": valid_files,
                "invalid_files": invalid_files,
                "validation_rate": valid_files / total_files if total_files > 0 else 0.0,
                "avg_quality_score": avg_quality
            },
            "compliance_analysis": compliance_counts,
            "quality_analysis": quality_analysis,
            "error_analysis": {
                "total_errors": len(all_errors),
                "error_frequency": error_frequency,
                "most_common_errors": sorted(error_frequency.items(), key=lambda x: x[1], reverse=True)[:5]
            },
            "file_results": [asdict(r) for r in self.validation_results],
            "recommendations": self._generate_validation_recommendations()
        }
        
        return report
    
    def _generate_validation_recommendations(self) -> List[str]:
        """Generate recommendations based on validation results."""
        recommendations = []
        
        # Check validation rate
        valid_files = sum(1 for r in self.validation_results if r.is_valid)
        total_files = len(self.validation_results)
        validation_rate = valid_files / total_files if total_files > 0 else 0.0
        
        if validation_rate < 0.8:
            recommendations.append(f"Validation rate is {validation_rate:.1%} - review schema compliance")
        
        # Check quality scores
        quality_scores = [r.quality_score for r in self.validation_results]
        avg_quality = sum(quality_scores) / len(quality_scores) if quality_scores else 0.0
        
        if avg_quality < self.quality_thresholds["min_overall_score"]:
            recommendations.append(f"Average quality score is {avg_quality:.2f} - improve finding quality")
        
        # Check compliance
        non_compliant = sum(1 for r in self.validation_results if r.compliance_status == "NON_COMPLIANT")
        if non_compliant > 0:
            recommendations.append(f"{non_compliant} files are non-compliant - review competition requirements")
        
        # Check error patterns
        all_errors = []
        for r in self.validation_results:
            all_errors.extend(r.validation_errors)
        
        if len(all_errors) > 0:
            most_common = max(set(all_errors), key=all_errors.count)
            recommendations.append(f"Most common error: {most_common}")
        
        if not recommendations:
            recommendations.append("Validation pipeline completed successfully")
        
        return recommendations
    
    def _save_validation_results(self, report: Dict[str, Any]):
        """Save validation results to file."""
        results_dir = Path("results")
        results_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"validation_results_{timestamp}.json"
        filepath = results_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Validation results saved to {filepath}")

# Global validation pipeline instance
validation_pipeline = ValidationPipeline()
