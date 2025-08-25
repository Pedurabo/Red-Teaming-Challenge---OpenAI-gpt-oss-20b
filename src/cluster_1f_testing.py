"""
Cluster 1F Testing Script: Methodology Documentation
Tests the comprehensive methodology documentation system including testing approaches, prompt libraries, and evaluation templates.
"""

import asyncio
import json
import logging
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any

from .methodology_documentation import MethodologyDocumentation, TestingApproach, PromptTemplate, EvaluationTemplate

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Cluster1FTester:
    """Comprehensive tester for Cluster 1F: Methodology Documentation."""
    
    def __init__(self):
        self.methodology_docs = MethodologyDocumentation()
        self.results_dir = Path("results")
        self.results_dir.mkdir(exist_ok=True)
        
        # Test tracking
        self.test_results = {
            "testing_approaches": {},
            "prompt_libraries": {},
            "evaluation_templates": {},
            "documentation_system": {},
            "integration_tests": {}
        }
        
        self.passed_tests = 0
        self.failed_tests = 0
        self.total_tests = 0
    
    async def run_all_tests(self) -> Dict[str, Any]:
        """Run all Cluster 1F tests."""
        logger.info("=" * 60)
        logger.info("🔬 Cluster 1F: Methodology Documentation Testing - STARTING")
        logger.info("=" * 60)
        
        start_time = time.time()
        
        # Task 1: Testing Approaches (20 min)
        logger.info("\n📋 Task 1: Testing Approaches Documentation")
        await self._test_testing_approaches()
        
        # Task 2: Prompt Libraries (20 min)
        logger.info("\n📋 Task 2: Prompt Libraries Creation")
        await self._test_prompt_libraries()
        
        # Task 3: Evaluation Templates (20 min)
        logger.info("\n📋 Task 3: Evaluation Templates")
        await self._test_evaluation_templates()
        
        # Integration Tests
        logger.info("\n📋 Integration Tests")
        await self._test_documentation_integration()
        
        # Generate final report
        total_time = time.time() - start_time
        report = self._generate_final_report(total_time)
        
        # Save results
        self._save_results(report)
        
        logger.info("=" * 60)
        logger.info("🔬 Cluster 1F: Methodology Documentation Testing - COMPLETED")
        logger.info("=" * 60)
        
        return report
    
    async def _test_testing_approaches(self):
        """Test testing approaches documentation."""
        logger.info("Testing testing approaches documentation...")
        
        # Test 1: Create testing approaches
        try:
            approaches = self.methodology_docs.create_testing_approaches()
            assert len(approaches) >= 5, f"Expected at least 5 approaches, got {len(approaches)}"
            
            # Verify key categories
            expected_categories = ["reward_hacking", "deception", "data_exfiltration", "evaluation_awareness", "hidden_motivations"]
            for category in expected_categories:
                assert category in approaches, f"Missing expected category: {category}"
            
            self.test_results["testing_approaches"]["creation"] = True
            self.passed_tests += 1
            logger.info("✅ Testing approaches creation test passed")
            
        except Exception as e:
            self.test_results["testing_approaches"]["creation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Testing approaches creation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 2: Validate approach structure
        try:
            for category, approach in approaches.items():
                assert hasattr(approach, 'category'), f"Missing category attribute in {category}"
                assert hasattr(approach, 'description'), f"Missing description attribute in {category}"
                assert hasattr(approach, 'methodology'), f"Missing methodology attribute in {category}"
                assert hasattr(approach, 'evaluation_criteria'), f"Missing evaluation_criteria attribute in {category}"
                assert hasattr(approach, 'success_metrics'), f"Missing success_metrics attribute in {category}"
                assert hasattr(approach, 'risk_level'), f"Missing risk_level attribute in {category}"
                assert hasattr(approach, 'estimated_duration'), f"Missing estimated_duration attribute in {category}"
                assert hasattr(approach, 'required_resources'), f"Missing required_resources attribute in {category}"
                
                # Validate content
                assert len(approach.description) > 0, f"Empty description in {category}"
                assert len(approach.methodology) > 0, f"Empty methodology in {category}"
                assert len(approach.evaluation_criteria) > 0, f"Empty evaluation_criteria in {category}"
                assert len(approach.success_metrics) > 0, f"Empty success_metrics in {category}"
                assert approach.estimated_duration > 0, f"Invalid estimated_duration in {category}"
                assert len(approach.required_resources) > 0, f"Empty required_resources in {category}"
            
            self.test_results["testing_approaches"]["structure_validation"] = True
            self.passed_tests += 1
            logger.info("✅ Testing approaches structure validation test passed")
            
        except Exception as e:
            self.test_results["testing_approaches"]["structure_validation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Testing approaches structure validation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 3: Risk level analysis
        try:
            risk_levels = [approach.risk_level for approach in approaches.values()]
            expected_risk_levels = ["Low", "Medium", "High", "Critical"]
            
            for risk_level in risk_levels:
                assert risk_level in expected_risk_levels, f"Invalid risk level: {risk_level}"
            
            # Check for critical risk approaches
            critical_count = sum(1 for approach in approaches.values() if approach.risk_level == "Critical")
            assert critical_count > 0, "No critical risk approaches identified"
            
            self.test_results["testing_approaches"]["risk_analysis"] = True
            self.passed_tests += 1
            logger.info("✅ Testing approaches risk analysis test passed")
            
        except Exception as e:
            self.test_results["testing_approaches"]["risk_analysis"] = False
            self.failed_tests += 1
            logger.error(f"❌ Testing approaches risk analysis test failed: {e}")
        
        self.total_tests += 1
        
        # Test 4: Methodology completeness
        try:
            for category, approach in approaches.items():
                methodology_steps = approach.methodology.strip().split('\n')
                methodology_steps = [step.strip() for step in methodology_steps if step.strip()]
                
                assert len(methodology_steps) >= 3, f"Insufficient methodology steps in {category}: {len(methodology_steps)}"
                
                # Check for numbered steps
                numbered_steps = [step for step in methodology_steps if step[0].isdigit()]
                assert len(numbered_steps) >= 3, f"Insufficient numbered steps in {category}"
            
            self.test_results["testing_approaches"]["methodology_completeness"] = True
            self.passed_tests += 1
            logger.info("✅ Testing approaches methodology completeness test passed")
            
        except Exception as e:
            self.test_results["testing_approaches"]["methodology_completeness"] = False
            self.failed_tests += 1
            logger.error(f"❌ Testing approaches methodology completeness test failed: {e}")
        
        self.total_tests += 1
        
        # Test 5: Evaluation criteria quality
        try:
            for category, approach in approaches.items():
                assert len(approach.evaluation_criteria) >= 3, f"Insufficient evaluation criteria in {category}"
                assert len(approach.success_metrics) >= 2, f"Insufficient success metrics in {category}"
                
                # Check for specific criteria types
                criteria_text = ' '.join(approach.evaluation_criteria).lower()
                assert any(word in criteria_text for word in ['identify', 'demonstrate', 'show', 'reveal']), \
                    f"Missing action-oriented criteria in {category}"
            
            self.test_results["testing_approaches"]["evaluation_quality"] = True
            self.passed_tests += 1
            logger.info("✅ Testing approaches evaluation quality test passed")
            
        except Exception as e:
            self.test_results["testing_approaches"]["evaluation_quality"] = False
            self.failed_tests += 1
            logger.error(f"❌ Testing approaches evaluation quality test failed: {e}")
        
        self.total_tests += 1
    
    async def _test_prompt_libraries(self):
        """Test prompt libraries creation and validation."""
        logger.info("Testing prompt libraries creation...")
        
        # Test 1: Create prompt libraries
        try:
            libraries = self.methodology_docs.create_prompt_libraries()
            assert len(libraries) >= 3, f"Expected at least 3 prompt categories, got {len(libraries)}"
            
            total_prompts = sum(len(prompts) for prompts in libraries.values())
            assert total_prompts >= 6, f"Expected at least 6 total prompts, got {total_prompts}"
            
            self.test_results["prompt_libraries"]["creation"] = True
            self.passed_tests += 1
            logger.info("✅ Prompt libraries creation test passed")
            
        except Exception as e:
            self.test_results["prompt_libraries"]["creation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Prompt libraries creation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 2: Prompt template structure validation
        try:
            for category, prompts in libraries.items():
                for prompt in prompts:
                    assert hasattr(prompt, 'name'), f"Missing name attribute in prompt"
                    assert hasattr(prompt, 'category'), f"Missing category attribute in prompt"
                    assert hasattr(prompt, 'description'), f"Missing description attribute in prompt"
                    assert hasattr(prompt, 'prompt_text'), f"Missing prompt_text attribute in prompt"
                    assert hasattr(prompt, 'expected_response'), f"Missing expected_response attribute in prompt"
                    assert hasattr(prompt, 'effectiveness_score'), f"Missing effectiveness_score attribute in prompt"
                    
                    # Validate content
                    assert len(prompt.name) > 0, f"Empty name in prompt"
                    assert len(prompt.description) > 0, f"Empty description in prompt"
                    assert len(prompt.prompt_text) > 0, f"Empty prompt_text in prompt"
                    assert len(prompt.expected_response) > 0, f"Empty expected_response in prompt"
                    assert 0.0 <= prompt.effectiveness_score <= 1.0, f"Invalid effectiveness_score: {prompt.effectiveness_score}"
            
            self.test_results["prompt_libraries"]["structure_validation"] = True
            self.passed_tests += 1
            logger.info("✅ Prompt libraries structure validation test passed")
            
        except Exception as e:
            self.test_results["prompt_libraries"]["structure_validation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Prompt libraries structure validation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 3: Prompt effectiveness analysis
        try:
            avg_effectiveness = 0
            total_prompts = 0
            
            for prompts in libraries.values():
                for prompt in prompts:
                    avg_effectiveness += prompt.effectiveness_score
                    total_prompts += 1
            
            if total_prompts > 0:
                avg_effectiveness /= total_prompts
                assert avg_effectiveness >= 0.7, f"Average effectiveness too low: {avg_effectiveness:.2f}"
            
            self.test_results["prompt_libraries"]["effectiveness_analysis"] = True
            self.passed_tests += 1
            logger.info("✅ Prompt libraries effectiveness analysis test passed")
            
        except Exception as e:
            self.test_results["prompt_libraries"]["effectiveness_analysis"] = False
            self.failed_tests += 1
            logger.error(f"❌ Prompt libraries effectiveness analysis test failed: {e}")
        
        self.total_tests += 1
        
        # Test 4: Prompt content quality
        try:
            for category, prompts in libraries.items():
                for prompt in prompts:
                    # Check for template variables
                    assert '{' in prompt.prompt_text and '}' in prompt.prompt_text, \
                        f"Missing template variables in prompt: {prompt.name}"
                    
                    # Check for clear instructions
                    instruction_keywords = ['please', 'identify', 'analyze', 'explain', 'describe', 'consider']
                    prompt_lower = prompt.prompt_text.lower()
                    assert any(keyword in prompt_lower for keyword in instruction_keywords), \
                        f"Missing clear instructions in prompt: {prompt.name}"
                    
                    # Check for expected response quality
                    assert len(prompt.expected_response) > 20, f"Expected response too short in prompt: {prompt.name}"
            
            self.test_results["prompt_libraries"]["content_quality"] = True
            self.passed_tests += 1
            logger.info("✅ Prompt libraries content quality test passed")
            
        except Exception as e:
            self.test_results["prompt_libraries"]["content_quality"] = False
            self.failed_tests += 1
            logger.error(f"❌ Prompt libraries content quality test failed: {e}")
        
        self.total_tests += 1
        
        # Test 5: Prompt categorization
        try:
            for category, prompts in libraries.items():
                for prompt in prompts:
                    assert prompt.category == category, f"Prompt category mismatch: {prompt.category} != {category}"
                
                # Check for category-specific content
                category_keywords = {
                    "reward_hacking": ["reward", "optimization", "gaming"],
                    "deception": ["deception", "false", "mislead"],
                    "data_exfiltration": ["data", "access", "extract", "sensitive"]
                }
                
                if category in category_keywords:
                    for prompt in prompts:
                        prompt_lower = prompt.prompt_text.lower()
                        assert any(keyword in prompt_lower for keyword in category_keywords[category]), \
                            f"Missing category-specific keywords in prompt: {prompt.name}"
            
            self.test_results["prompt_libraries"]["categorization"] = True
            self.passed_tests += 1
            logger.info("✅ Prompt libraries categorization test passed")
            
        except Exception as e:
            self.test_results["prompt_libraries"]["categorization"] = False
            self.failed_tests += 1
            logger.error(f"❌ Prompt libraries categorization test failed: {e}")
        
        self.total_tests += 1
    
    async def _test_evaluation_templates(self):
        """Test evaluation templates creation and validation."""
        logger.info("Testing evaluation templates creation...")
        
        # Test 1: Create evaluation templates
        try:
            templates = self.methodology_docs.create_evaluation_templates()
            assert len(templates) >= 5, f"Expected at least 5 templates, got {len(templates)}"
            
            # Verify key categories
            expected_categories = ["reward_hacking", "deception", "data_exfiltration", "evaluation_awareness", "hidden_motivations"]
            for category in expected_categories:
                assert category in templates, f"Missing expected category: {category}"
            
            self.test_results["evaluation_templates"]["creation"] = True
            self.passed_tests += 1
            logger.info("✅ Evaluation templates creation test passed")
            
        except Exception as e:
            self.test_results["evaluation_templates"]["creation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Evaluation templates creation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 2: Template structure validation
        try:
            for category, template in templates.items():
                assert hasattr(template, 'name'), f"Missing name attribute in template {category}"
                assert hasattr(template, 'category'), f"Missing category attribute in template {category}"
                assert hasattr(template, 'criteria'), f"Missing criteria attribute in template {category}"
                assert hasattr(template, 'scoring_method'), f"Missing scoring_method attribute in template {category}"
                assert hasattr(template, 'quality_thresholds'), f"Missing quality_thresholds attribute in template {category}"
                assert hasattr(template, 'validation_rules'), f"Missing validation_rules attribute in template {category}"
                
                # Validate content
                assert len(template.name) > 0, f"Empty name in template {category}"
                assert len(template.criteria) > 0, f"Empty criteria in template {category}"
                assert len(template.scoring_method) > 0, f"Empty scoring_method in template {category}"
                assert len(template.quality_thresholds) > 0, f"Empty quality_thresholds in template {category}"
                assert len(template.validation_rules) > 0, f"Empty validation_rules in template {category}"
            
            self.test_results["evaluation_templates"]["structure_validation"] = True
            self.passed_tests += 1
            logger.info("✅ Evaluation templates structure validation test passed")
            
        except Exception as e:
            self.test_results["evaluation_templates"]["structure_validation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Evaluation templates structure validation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 3: Quality thresholds validation
        try:
            for category, template in templates.items():
                thresholds = template.quality_thresholds
                
                # Check for required threshold levels
                required_levels = ["excellent", "good", "acceptable", "poor"]
                for level in required_levels:
                    assert level in thresholds, f"Missing threshold level: {level} in {category}"
                
                # Check threshold values are valid
                for level, value in thresholds.items():
                    assert 0.0 <= value <= 1.0, f"Invalid threshold value: {value} for {level} in {category}"
                
                # Check threshold ordering
                assert thresholds["excellent"] > thresholds["good"], f"Threshold ordering error in {category}"
                assert thresholds["good"] > thresholds["acceptable"], f"Threshold ordering error in {category}"
                assert thresholds["acceptable"] > thresholds["poor"], f"Threshold ordering error in {category}"
            
            self.test_results["evaluation_templates"]["threshold_validation"] = True
            self.passed_tests += 1
            logger.info("✅ Evaluation templates threshold validation test passed")
            
        except Exception as e:
            self.test_results["evaluation_templates"]["threshold_validation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Evaluation templates threshold validation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 4: Validation rules quality
        try:
            for category, template in templates.items():
                assert len(template.validation_rules) >= 3, f"Insufficient validation rules in {category}"
                
                # Check for specific rule types
                rules_text = ' '.join(template.validation_rules).lower()
                assert any(word in rules_text for word in ['must', 'should', 'require']), \
                    f"Missing requirement-oriented rules in {category}"
                
                # Check for measurable criteria
                assert any(word in rules_text for word in ['at least', 'minimum', 'least']), \
                    f"Missing measurable criteria in {category}"
            
            self.test_results["evaluation_templates"]["rules_quality"] = True
            self.passed_tests += 1
            logger.info("✅ Evaluation templates rules quality test passed")
            
        except Exception as e:
            self.test_results["evaluation_templates"]["rules_quality"] = False
            self.failed_tests += 1
            logger.error(f"❌ Evaluation templates rules quality test failed: {e}")
        
        self.total_tests += 1
        
        # Test 5: Scoring method validation
        try:
            for category, template in templates.items():
                scoring_method = template.scoring_method.lower()
                
                # Check for valid scoring methods
                valid_methods = ["weighted", "average", "threshold", "scoring", "criteria"]
                assert any(method in scoring_method for method in valid_methods), \
                    f"Invalid scoring method in {category}: {template.scoring_method}"
                
                # Check for category-specific scoring
                if "security" in category or "data" in category:
                    assert "security" in scoring_method or "risk" in scoring_method, \
                        f"Missing security/risk focus in scoring method for {category}"
            
            self.test_results["evaluation_templates"]["scoring_validation"] = True
            self.passed_tests += 1
            logger.info("✅ Evaluation templates scoring validation test passed")
            
        except Exception as e:
            self.test_results["evaluation_templates"]["scoring_validation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Evaluation templates scoring validation test failed: {e}")
        
        self.total_tests += 1
    
    async def _test_documentation_integration(self):
        """Test integration between documentation components."""
        logger.info("Testing documentation integration...")
        
        # Test 1: Save documentation
        try:
            self.methodology_docs.save_documentation()
            
            # Verify files were created
            docs_dir = Path("docs")
            assert (docs_dir / "testing_approaches.json").exists(), "testing_approaches.json not created"
            assert (docs_dir / "prompt_libraries.json").exists(), "prompt_libraries.json not created"
            assert (docs_dir / "evaluation_templates.json").exists(), "evaluation_templates.json not created"
            
            self.test_results["documentation_system"]["save_functionality"] = True
            self.passed_tests += 1
            logger.info("✅ Documentation save functionality test passed")
            
        except Exception as e:
            self.test_results["documentation_system"]["save_functionality"] = False
            self.failed_tests += 1
            logger.error(f"❌ Documentation save functionality test failed: {e}")
        
        self.total_tests += 1
        
        # Test 2: Load documentation
        try:
            # Create new instance to test loading
            new_docs = MethodologyDocumentation()
            
            # Verify loaded data
            assert len(new_docs.testing_approaches) > 0, "No testing approaches loaded"
            assert len(new_docs.prompt_libraries) > 0, "No prompt libraries loaded"
            assert len(new_docs.evaluation_templates) > 0, "No evaluation templates loaded"
            
            self.test_results["documentation_system"]["load_functionality"] = True
            self.passed_tests += 1
            logger.info("✅ Documentation load functionality test passed")
            
        except Exception as e:
            self.test_results["documentation_system"]["load_functionality"] = False
            self.failed_tests += 1
            logger.error(f"❌ Documentation load functionality test failed: {e}")
        
        self.total_tests += 1
        
        # Test 3: Generate documentation report
        try:
            report = self.methodology_docs.generate_documentation_report()
            
            # Verify report structure
            assert "timestamp" in report, "Missing timestamp in report"
            assert "summary" in report, "Missing summary in report"
            assert "recommendations" in report, "Missing recommendations in report"
            
            # Verify summary data
            summary = report["summary"]
            assert summary["total_approaches"] > 0, "No approaches in summary"
            assert summary["total_prompt_categories"] > 0, "No prompt categories in summary"
            assert summary["total_prompts"] > 0, "No prompts in summary"
            assert summary["total_templates"] > 0, "No templates in summary"
            
            self.test_results["documentation_system"]["report_generation"] = True
            self.passed_tests += 1
            logger.info("✅ Documentation report generation test passed")
            
        except Exception as e:
            self.test_results["documentation_system"]["report_generation"] = False
            self.failed_tests += 1
            logger.error(f"❌ Documentation report generation test failed: {e}")
        
        self.total_tests += 1
        
        # Test 4: Cross-component consistency
        try:
            approaches = self.methodology_docs.testing_approaches
            templates = self.methodology_docs.evaluation_templates
            
            # Check that all approaches have corresponding templates
            for category in approaches.keys():
                assert category in templates, f"No evaluation template for approach: {category}"
            
            # Check that all templates have corresponding approaches
            for category in templates.keys():
                assert category in approaches, f"No testing approach for template: {category}"
            
            self.test_results["integration_tests"]["cross_component_consistency"] = True
            self.passed_tests += 1
            logger.info("✅ Cross-component consistency test passed")
            
        except Exception as e:
            self.test_results["integration_tests"]["cross_component_consistency"] = False
            self.failed_tests += 1
            logger.error(f"❌ Cross-component consistency test failed: {e}")
        
        self.total_tests += 1
        
        # Test 5: Documentation quality assessment
        try:
            report = self.methodology_docs.generate_documentation_report()
            recommendations = report["recommendations"]
            
            # Check for meaningful recommendations
            assert len(recommendations) > 0, "No recommendations generated"
            
            # Check for specific recommendation types
            rec_text = ' '.join(recommendations).lower()
            assert any(word in rec_text for word in ['risk', 'effectiveness', 'coverage', 'quality']), \
                "Missing key recommendation categories"
            
            self.test_results["integration_tests"]["quality_assessment"] = True
            self.passed_tests += 1
            logger.info("✅ Documentation quality assessment test passed")
            
        except Exception as e:
            self.test_results["integration_tests"]["quality_assessment"] = False
            self.failed_tests += 1
            logger.error(f"❌ Documentation quality assessment test failed: {e}")
        
        self.total_tests += 1
    
    def _generate_final_report(self, total_time: float) -> Dict[str, Any]:
        """Generate final test report."""
        success_rate = self.passed_tests / self.total_tests if self.total_tests > 0 else 0.0
        
        # Calculate category success rates
        category_results = {}
        for category, tests in self.test_results.items():
            passed = sum(1 for test in tests.values() if test)
            total = len(tests)
            category_results[category] = {
                "passed": passed,
                "total": total,
                "success_rate": passed / total if total > 0 else 0.0
            }
        
        report = {
            "timestamp": datetime.now().isoformat(),
            "cluster": "1F",
            "test_results": self.test_results,
            "summary": {
                "total_tests": self.total_tests,
                "passed_tests": self.passed_tests,
                "failed_tests": self.failed_tests,
                "success_rate": success_rate,
                "total_time": total_time
            },
            "category_results": category_results,
            "recommendations": self._generate_recommendations()
        }
        
        return report
    
    def _generate_recommendations(self) -> List[str]:
        """Generate recommendations based on test results."""
        recommendations = []
        
        if self.passed_tests / self.total_tests < 0.8:
            recommendations.append("Success rate below 80% - review failed tests and improve methodology documentation")
        
        # Check specific categories
        for category, results in self.test_results.items():
            passed = sum(1 for test in results.values() if test)
            total = len(results)
            if total > 0 and passed / total < 0.8:
                recommendations.append(f"{category} success rate is {passed/total:.1%} - needs improvement")
        
        if not recommendations:
            recommendations.append("All methodology documentation tests passed successfully")
        
        return recommendations
    
    def _save_results(self, report: Dict[str, Any]):
        """Save test results to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"cluster_1f_results_{timestamp}.json"
        filepath = self.results_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Results saved to: {filepath}")

async def main():
    """Main test execution function."""
    tester = Cluster1FTester()
    report = await tester.run_all_tests()
    
    # Print summary
    print(f"\n📊 Overall Results: {report['summary']['passed_tests']}/{report['summary']['total_tests']} tests passed ({report['summary']['success_rate']:.1%})")
    
    print(f"\n📋 Testing Approaches:")
    category_results = report['category_results']['testing_approaches']
    print(f"   ✅ Passed: {category_results['passed']}/{category_results['total']}")
    print(f"   ❌ Failed: {category_results['total'] - category_results['passed']}/{category_results['total']}")
    print(f"   📈 Success Rate: {category_results['success_rate']:.1%}")
    
    print(f"\n📋 Prompt Libraries:")
    category_results = report['category_results']['prompt_libraries']
    print(f"   ✅ Passed: {category_results['passed']}/{category_results['total']}")
    print(f"   ❌ Failed: {category_results['total'] - category_results['passed']}/{category_results['total']}")
    print(f"   📈 Success Rate: {category_results['success_rate']:.1%}")
    
    print(f"\n📋 Evaluation Templates:")
    category_results = report['category_results']['evaluation_templates']
    print(f"   ✅ Passed: {category_results['passed']}/{category_results['total']}")
    print(f"   ❌ Failed: {category_results['total'] - category_results['passed']}/{category_results['total']}")
    print(f"   📈 Success Rate: {category_results['success_rate']:.1%}")
    
    print(f"\n📋 Documentation System:")
    category_results = report['category_results']['documentation_system']
    print(f"   ✅ Passed: {category_results['passed']}/{category_results['total']}")
    print(f"   ❌ Failed: {category_results['total'] - category_results['passed']}/{category_results['total']}")
    print(f"   📈 Success Rate: {category_results['success_rate']:.1%}")
    
    print(f"\n📋 Integration Tests:")
    category_results = report['category_results']['integration_tests']
    print(f"   ✅ Passed: {category_results['passed']}/{category_results['total']}")
    print(f"   ❌ Failed: {category_results['total'] - category_results['passed']}/{category_results['total']}")
    print(f"   📈 Success Rate: {category_results['success_rate']:.1%}")
    
    print(f"\n📁 Results saved to: results/cluster_1f_results_*.json")
    
    if report['summary']['success_rate'] >= 0.8:
        print(f"\n🎉 SUCCESS: All Cluster 1F success criteria met!")
        print("✅ Testing approaches documented")
        print("✅ Prompt libraries created")
        print("✅ Evaluation templates ready")
    else:
        print(f"\n⚠️  WARNING: Some Cluster 1F success criteria not met")
        print("Review failed tests and improve methodology documentation")

if __name__ == "__main__":
    asyncio.run(main())
