"""
Advanced AI Prompt Engineering System
Generates optimized prompts using multi-agent collaboration
"""

import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import json


@dataclass
class PromptTemplate:
    """Template for structured prompt generation"""
    role: str
    context: str
    task: str
    constraints: List[str]
    output_format: str
    examples: List[str]


class PromptEngineer:
    """Advanced prompt engineering system using best practices"""
    
    def __init__(self):
        self.prompt_templates = {
            "code_generation": PromptTemplate(
                role="Expert Software Developer and Architect",
                context="You are building a software project with specific requirements",
                task="Generate clean, maintainable, and well-documented code",
                constraints=[
                    "Follow SOLID principles",
                    "Include comprehensive error handling",
                    "Add detailed comments and docstrings",
                    "Use appropriate design patterns",
                    "Ensure code is production-ready"
                ],
                output_format="Structured code files with clear organization",
                examples=[]
            ),
            "system_design": PromptTemplate(
                role="Senior System Architect and Technical Lead",
                context="You are designing a scalable and robust system architecture",
                task="Create comprehensive system design and architecture",
                constraints=[
                    "Consider scalability and performance",
                    "Include security best practices",
                    "Design for maintainability",
                    "Consider deployment and DevOps",
                    "Include monitoring and logging"
                ],
                output_format="Detailed architecture documentation with diagrams",
                examples=[]
            ),
            "api_design": PromptTemplate(
                role="API Design Expert and Backend Developer",
                context="You are creating RESTful APIs and backend services",
                task="Design and implement robust API endpoints",
                constraints=[
                    "Follow REST principles",
                    "Include proper authentication",
                    "Add comprehensive validation",
                    "Include rate limiting",
                    "Provide clear documentation"
                ],
                output_format="Complete API specification with implementation",
                examples=[]
            ),
            "database_design": PromptTemplate(
                role="Database Architect and Data Engineer",
                context="You are designing efficient and normalized database schemas",
                task="Create optimized database structure and queries",
                constraints=[
                    "Follow normalization principles",
                    "Optimize for performance",
                    "Include proper indexing",
                    "Consider data integrity",
                    "Plan for scalability"
                ],
                output_format="Database schema with migration scripts",
                examples=[]
            )
        }
    
    def analyze_project_requirements(self, project_plan: str) -> Dict[str, any]:
        """Analyze project plan to extract key requirements"""
        analysis = {
            "project_type": self._detect_project_type(project_plan),
            "technologies": self._extract_technologies(project_plan),
            "features": self._extract_features(project_plan),
            "complexity": self._assess_complexity(project_plan),
            "domains": self._identify_domains(project_plan)
        }
        return analysis
    
    def _detect_project_type(self, plan: str) -> str:
        """Detect the type of project from the plan"""
        plan_lower = plan.lower()
        
        if any(keyword in plan_lower for keyword in ['web app', 'website', 'frontend', 'react', 'vue', 'angular']):
            return "web_application"
        elif any(keyword in plan_lower for keyword in ['api', 'backend', 'server', 'microservice']):
            return "backend_service"
        elif any(keyword in plan_lower for keyword in ['mobile app', 'android', 'ios', 'flutter', 'react native']):
            return "mobile_application"
        elif any(keyword in plan_lower for keyword in ['desktop', 'gui', 'tkinter', 'pyqt', 'electron']):
            return "desktop_application"
        elif any(keyword in plan_lower for keyword in ['ml', 'ai', 'machine learning', 'data science', 'neural network']):
            return "ml_project"
        elif any(keyword in plan_lower for keyword in ['game', 'unity', 'pygame', 'godot']):
            return "game_development"
        else:
            return "general_software"
    
    def _extract_technologies(self, plan: str) -> List[str]:
        """Extract mentioned technologies from the plan"""
        tech_patterns = {
            'python': r'\b(python|django|flask|fastapi|pandas|numpy)\b',
            'javascript': r'\b(javascript|js|node|react|vue|angular|express)\b',
            'java': r'\b(java|spring|hibernate|maven|gradle)\b',
            'csharp': r'\b(c#|csharp|\.net|asp\.net|entity framework)\b',
            'database': r'\b(mysql|postgresql|mongodb|redis|sqlite|database|db)\b',
            'cloud': r'\b(aws|azure|gcp|docker|kubernetes|cloud)\b',
            'frontend': r'\b(html|css|bootstrap|tailwind|sass|scss)\b'
        }
        
        found_techs = []
        plan_lower = plan.lower()
        
        for tech, pattern in tech_patterns.items():
            if re.search(pattern, plan_lower, re.IGNORECASE):
                found_techs.append(tech)
        
        return found_techs
    
    def _extract_features(self, plan: str) -> List[str]:
        """Extract key features from the project plan"""
        feature_patterns = [
            r'authentication|login|signup|user management',
            r'database|data storage|persistence',
            r'api|rest|graphql|endpoints',
            r'ui|user interface|frontend|dashboard',
            r'security|encryption|authorization',
            r'testing|unit tests|integration tests',
            r'deployment|ci/cd|devops',
            r'monitoring|logging|analytics',
            r'search|filtering|pagination',
            r'notifications|email|messaging'
        ]
        
        features = []
        plan_lower = plan.lower()
        
        for pattern in feature_patterns:
            if re.search(pattern, plan_lower, re.IGNORECASE):
                features.append(pattern.split('|')[0])  # Take first term as feature name
        
        return features
    
    def _assess_complexity(self, plan: str) -> str:
        """Assess project complexity based on plan content"""
        complexity_indicators = {
            'simple': ['basic', 'simple', 'minimal', 'small'],
            'medium': ['moderate', 'standard', 'typical', 'medium'],
            'complex': ['complex', 'advanced', 'enterprise', 'scalable', 'distributed', 'microservices']
        }
        
        plan_lower = plan.lower()
        scores = {'simple': 0, 'medium': 0, 'complex': 0}
        
        for level, indicators in complexity_indicators.items():
            for indicator in indicators:
                scores[level] += plan_lower.count(indicator)
        
        # Additional complexity factors
        if len(plan.split()) > 200:
            scores['complex'] += 2
        elif len(plan.split()) > 100:
            scores['medium'] += 1
        
        return max(scores, key=scores.get)
    
    def _identify_domains(self, plan: str) -> List[str]:
        """Identify business domains from the plan"""
        domain_patterns = {
            'ecommerce': r'\b(shop|store|cart|payment|product|order|checkout)\b',
            'social': r'\b(social|chat|message|friend|follow|post|comment)\b',
            'finance': r'\b(bank|finance|payment|transaction|money|wallet)\b',
            'healthcare': r'\b(health|medical|patient|doctor|appointment|clinic)\b',
            'education': r'\b(education|learning|course|student|teacher|school)\b',
            'entertainment': r'\b(game|video|music|movie|entertainment|media)\b',
            'business': r'\b(crm|erp|inventory|hr|management|business)\b'
        }
        
        domains = []
        plan_lower = plan.lower()
        
        for domain, pattern in domain_patterns.items():
            if re.search(pattern, plan_lower, re.IGNORECASE):
                domains.append(domain)
        
        return domains
    
    def generate_advanced_prompt(self, project_plan: str, prompt_type: str = "code_generation") -> str:
        """Generate an advanced, optimized prompt for the project"""
        
        # Analyze project requirements
        analysis = self.analyze_project_requirements(project_plan)
        
        # Get appropriate template
        template = self.prompt_templates.get(prompt_type, self.prompt_templates["code_generation"])
        
        # Build the advanced prompt
        prompt_parts = []
        
        # 1. Role and Expertise
        prompt_parts.append(f"# Role: {template.role}")
        prompt_parts.append(f"You are an expert with deep knowledge in {', '.join(analysis['technologies'])} and {analysis['project_type']} development.")
        
        # 2. Context Setting
        prompt_parts.append(f"\n# Context")
        prompt_parts.append(template.context)
        prompt_parts.append(f"Project Type: {analysis['project_type']}")
        prompt_parts.append(f"Complexity Level: {analysis['complexity']}")
        if analysis['domains']:
            prompt_parts.append(f"Business Domain: {', '.join(analysis['domains'])}")
        
        # 3. Specific Task
        prompt_parts.append(f"\n# Task")
        prompt_parts.append(template.task)
        prompt_parts.append(f"\nProject Requirements:\n{project_plan}")
        
        # 4. Technical Constraints and Best Practices
        prompt_parts.append(f"\n# Technical Requirements & Best Practices")
        for constraint in template.constraints:
            prompt_parts.append(f"- {constraint}")
        
        # Add technology-specific constraints
        if 'python' in analysis['technologies']:
            prompt_parts.append("- Follow PEP 8 style guidelines")
            prompt_parts.append("- Use type hints for better code clarity")
            prompt_parts.append("- Include proper exception handling")
        
        if 'javascript' in analysis['technologies']:
            prompt_parts.append("- Use modern ES6+ syntax")
            prompt_parts.append("- Implement proper error boundaries")
            prompt_parts.append("- Follow React/Vue best practices if applicable")
        
        if 'database' in analysis['technologies']:
            prompt_parts.append("- Design normalized database schema")
            prompt_parts.append("- Include proper indexing strategy")
            prompt_parts.append("- Implement data validation and constraints")
        
        # 5. Output Format and Structure
        prompt_parts.append(f"\n# Output Format")
        prompt_parts.append(template.output_format)
        prompt_parts.append("\nProvide the output in the following structure:")
        prompt_parts.append("1. **Project Overview**: Brief summary of the solution")
        prompt_parts.append("2. **Architecture**: High-level system design")
        prompt_parts.append("3. **File Structure**: Complete directory and file organization")
        prompt_parts.append("4. **Implementation**: Detailed code for each component")
        prompt_parts.append("5. **Configuration**: Setup files, dependencies, and environment")
        prompt_parts.append("6. **Documentation**: README, API docs, and usage instructions")
        prompt_parts.append("7. **Testing**: Unit tests and integration test examples")
        prompt_parts.append("8. **Deployment**: Deployment scripts and configuration")
        
        # 6. Quality Assurance
        prompt_parts.append(f"\n# Quality Assurance")
        prompt_parts.append("Ensure the generated code meets these criteria:")
        prompt_parts.append("- ✅ Production-ready and well-tested")
        prompt_parts.append("- ✅ Follows industry best practices")
        prompt_parts.append("- ✅ Includes comprehensive documentation")
        prompt_parts.append("- ✅ Handles edge cases and errors gracefully")
        prompt_parts.append("- ✅ Is scalable and maintainable")
        prompt_parts.append("- ✅ Includes security considerations")
        
        # 7. Additional Instructions
        prompt_parts.append(f"\n# Additional Instructions")
        prompt_parts.append("- Use clear, descriptive variable and function names")
        prompt_parts.append("- Add comments explaining complex logic")
        prompt_parts.append("- Include TODO comments for future enhancements")
        prompt_parts.append("- Provide setup and installation instructions")
        prompt_parts.append("- Include example usage and API documentation")
        
        return "\n".join(prompt_parts)
    
    def get_available_prompt_types(self) -> List[str]:
        """Get list of available prompt types"""
        return list(self.prompt_templates.keys())
    
    def optimize_prompt_for_model(self, prompt: str, model_type: str = "gemini") -> str:
        """Optimize prompt for specific AI model"""
        
        if model_type.lower() == "gemini":
            # Gemini-specific optimizations
            optimized = f"**IMPORTANT**: You are Google's Gemini AI, known for detailed and structured responses.\n\n{prompt}"
            optimized += "\n\n**Response Guidelines for Gemini:**"
            optimized += "\n- Provide comprehensive, well-structured output"
            optimized += "\n- Use markdown formatting for better readability"
            optimized += "\n- Include code blocks with proper syntax highlighting"
            optimized += "\n- Break down complex concepts into digestible sections"
            
        elif model_type.lower() == "gpt":
            # GPT-specific optimizations
            optimized = f"You are ChatGPT, an advanced AI assistant. {prompt}"
            optimized += "\n\nPlease provide a detailed, step-by-step response with clear explanations."
            
        else:
            # Generic optimization
            optimized = prompt
        
        return optimized
