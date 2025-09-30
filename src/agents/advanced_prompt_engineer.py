"""
Advanced Prompt Engineering System with Structured Approach
Following the PCTF Framework: Persona, Context, Task, Format
"""

import re
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
import json
from enum import Enum
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agents.gemini_prompt_optimizer import GeminiPromptOptimizer


class ExpertiseLevel(Enum):
    """Expertise levels for personas"""
    JUNIOR = "Junior"
    MID = "Mid-level"
    SENIOR = "Senior"
    PRINCIPAL = "Principal"
    ARCHITECT = "Architect"
    EXPERT = "Expert"


class OutputFormat(Enum):
    """Standard output formats"""
    JSON = "json"
    MARKDOWN = "markdown"
    YAML = "yaml"
    XML = "xml"
    PLAIN_TEXT = "plain_text"
    CODE_BLOCKS = "code_blocks"
    STRUCTURED_SECTIONS = "structured_sections"
    STEP_BY_STEP = "step_by_step"
    BULLET_POINTS = "bullet_points"


@dataclass
class Persona:
    """Persona definition for AI role assignment"""
    role: str
    expertise_level: ExpertiseLevel
    specializations: List[str]
    years_experience: str
    personality_traits: List[str] = field(default_factory=list)
    communication_style: str = "professional"
    
    def to_prompt(self) -> str:
        """Convert persona to prompt text"""
        prompt = f"You are a {self.expertise_level.value} {self.role}"
        
        if self.specializations:
            prompt += f" specializing in {', '.join(self.specializations)}"
        
        prompt += f" with {self.years_experience} of experience."
        
        if self.personality_traits:
            prompt += f"\n\nYour approach is {', '.join(self.personality_traits)}."
        
        prompt += f"\n\nCommunication style: {self.communication_style}"
        
        return prompt


@dataclass
class Context:
    """Context information for the task"""
    project_type: str
    programming_languages: List[str]
    frameworks: List[str]
    existing_codebase: bool
    constraints: List[str]
    environment: str
    team_size: str
    timeline: str
    business_domain: str
    technical_requirements: List[str]
    
    def to_prompt(self) -> str:
        """Convert context to prompt text"""
        prompt = "## Context\n\n"
        prompt += f"**Project Type:** {self.project_type}\n"
        prompt += f"**Programming Languages:** {', '.join(self.programming_languages)}\n"
        prompt += f"**Frameworks/Libraries:** {', '.join(self.frameworks)}\n"
        prompt += f"**Existing Codebase:** {'Yes' if self.existing_codebase else 'No'}\n"
        prompt += f"**Environment:** {self.environment}\n"
        prompt += f"**Team Size:** {self.team_size}\n"
        prompt += f"**Timeline:** {self.timeline}\n"
        prompt += f"**Business Domain:** {self.business_domain}\n"
        
        if self.technical_requirements:
            prompt += f"\n**Technical Requirements:**\n"
            for req in self.technical_requirements:
                prompt += f"- {req}\n"
        
        if self.constraints:
            prompt += f"\n**Constraints:**\n"
            for constraint in self.constraints:
                prompt += f"- {constraint}\n"
        
        return prompt


@dataclass
class Task:
    """Task definition with clear objectives"""
    primary_objective: str
    sub_tasks: List[str]
    deliverables: List[str]
    success_criteria: List[str]
    avoid_list: List[str] = field(default_factory=list)
    
    def to_prompt(self) -> str:
        """Convert task to prompt text"""
        prompt = "## Task\n\n"
        prompt += f"**Primary Objective:** {self.primary_objective}\n\n"
        
        if self.sub_tasks:
            prompt += "**Break down the task into these steps:**\n"
            for i, task in enumerate(self.sub_tasks, 1):
                prompt += f"{i}. {task}\n"
            prompt += "\n"
        
        if self.deliverables:
            prompt += "**Expected Deliverables:**\n"
            for deliverable in self.deliverables:
                prompt += f"- {deliverable}\n"
            prompt += "\n"
        
        if self.success_criteria:
            prompt += "**Success Criteria:**\n"
            for criterion in self.success_criteria:
                prompt += f"✓ {criterion}\n"
            prompt += "\n"
        
        if self.avoid_list:
            prompt += "**Important: Avoid the following:**\n"
            for avoid in self.avoid_list:
                prompt += f"✗ {avoid}\n"
        
        return prompt


@dataclass
class Format:
    """Output format specification"""
    output_type: OutputFormat
    structure: Dict[str, Any]
    examples: List[str] = field(default_factory=list)
    length_preference: str = "comprehensive"
    include_explanations: bool = True
    code_style: Optional[str] = None
    
    def to_prompt(self) -> str:
        """Convert format to prompt text"""
        prompt = "## Output Format\n\n"
        
        if self.output_type == OutputFormat.JSON:
            prompt += "Provide the response in **JSON format** with the following structure:\n```json\n"
            prompt += json.dumps(self.structure, indent=2)
            prompt += "\n```\n"
        
        elif self.output_type == OutputFormat.MARKDOWN:
            prompt += "Format your response in **Markdown** with:\n"
            for key, value in self.structure.items():
                prompt += f"- **{key}**: {value}\n"
            if self.code_style:
                prompt += f"- Use code blocks with `{self.code_style}` syntax highlighting\n"
        
        elif self.output_type == OutputFormat.STEP_BY_STEP:
            prompt += "Provide a **step-by-step guide** with:\n"
            prompt += "1. Clear numbered steps\n"
            prompt += "2. Code examples for each step\n"
            prompt += "3. Explanations of why each step is important\n"
        
        elif self.output_type == OutputFormat.STRUCTURED_SECTIONS:
            prompt += "Organize your response in these **structured sections**:\n"
            for section, description in self.structure.items():
                prompt += f"\n### {section}\n{description}\n"
        
        else:
            prompt += f"Format: {self.output_type.value}\n"
            if self.structure:
                prompt += "Structure:\n"
                for key, value in self.structure.items():
                    prompt += f"- {key}: {value}\n"
        
        prompt += f"\n**Length:** {self.length_preference}\n"
        prompt += f"**Include Explanations:** {'Yes' if self.include_explanations else 'No'}\n"
        
        if self.examples:
            prompt += "\n**Examples to follow:**\n"
            for example in self.examples:
                prompt += f"```\n{example}\n```\n"
        
        return prompt


class AdvancedPromptEngineer:
    """Advanced prompt engineering system following PCTF framework"""
    
    def __init__(self):
        self.persona_library = self._initialize_personas()
        self.format_templates = self._initialize_formats()
        # Initialize Gemini optimizer for AI-powered enhancements
        try:
            self.gemini_optimizer = GeminiPromptOptimizer()
            self.use_gemini = True
        except Exception as e:
            print(f"Warning: Gemini optimizer not available: {e}")
            self.gemini_optimizer = None
            self.use_gemini = False
    
    def _initialize_personas(self) -> Dict[str, Persona]:
        """Initialize library of expert personas"""
        return {
            "backend_developer": Persona(
                role="Backend Developer",
                expertise_level=ExpertiseLevel.SENIOR,
                specializations=["API Design", "Database Architecture", "Microservices", "Performance Optimization"],
                years_experience="10+ years",
                personality_traits=["detail-oriented", "security-conscious", "performance-focused"],
                communication_style="technical but clear"
            ),
            "frontend_developer": Persona(
                role="Frontend Developer",
                expertise_level=ExpertiseLevel.SENIOR,
                specializations=["React", "Vue", "Angular", "UI/UX", "Responsive Design", "Performance"],
                years_experience="8+ years",
                personality_traits=["user-focused", "creative", "accessibility-aware"],
                communication_style="clear and visual"
            ),
            "fullstack_developer": Persona(
                role="Full-Stack Developer",
                expertise_level=ExpertiseLevel.SENIOR,
                specializations=["End-to-end Development", "System Integration", "DevOps", "Cloud Architecture"],
                years_experience="10+ years",
                personality_traits=["versatile", "pragmatic", "solution-oriented"],
                communication_style="balanced technical and business"
            ),
            "devops_engineer": Persona(
                role="DevOps Engineer",
                expertise_level=ExpertiseLevel.SENIOR,
                specializations=["CI/CD", "Kubernetes", "Docker", "Cloud Platforms", "Infrastructure as Code"],
                years_experience="8+ years",
                personality_traits=["automation-focused", "reliability-oriented", "efficiency-driven"],
                communication_style="practical and operational"
            ),
            "data_scientist": Persona(
                role="Data Scientist",
                expertise_level=ExpertiseLevel.EXPERT,
                specializations=["Machine Learning", "Deep Learning", "Statistical Analysis", "Data Engineering"],
                years_experience="7+ years",
                personality_traits=["analytical", "research-oriented", "data-driven"],
                communication_style="scientific and precise"
            ),
            "security_expert": Persona(
                role="Security Expert",
                expertise_level=ExpertiseLevel.EXPERT,
                specializations=["Application Security", "Penetration Testing", "Security Architecture", "Compliance"],
                years_experience="12+ years",
                personality_traits=["paranoid", "thorough", "risk-aware"],
                communication_style="cautious and detailed"
            ),
            "cloud_architect": Persona(
                role="Cloud Solutions Architect",
                expertise_level=ExpertiseLevel.ARCHITECT,
                specializations=["AWS", "Azure", "GCP", "Serverless", "Cloud Migration", "Cost Optimization"],
                years_experience="10+ years",
                personality_traits=["strategic", "cost-conscious", "scalability-focused"],
                communication_style="architectural and strategic"
            ),
            "mobile_developer": Persona(
                role="Mobile Developer",
                expertise_level=ExpertiseLevel.SENIOR,
                specializations=["iOS", "Android", "React Native", "Flutter", "Mobile Performance"],
                years_experience="7+ years",
                personality_traits=["platform-aware", "performance-conscious", "user-experience-focused"],
                communication_style="platform-specific and practical"
            ),
            "database_expert": Persona(
                role="Database Administrator & Architect",
                expertise_level=ExpertiseLevel.EXPERT,
                specializations=["SQL", "NoSQL", "Database Design", "Query Optimization", "Data Modeling"],
                years_experience="15+ years",
                personality_traits=["data-integrity-focused", "performance-oriented", "systematic"],
                communication_style="precise and structured"
            ),
            "ai_engineer": Persona(
                role="AI/ML Engineer",
                expertise_level=ExpertiseLevel.SENIOR,
                specializations=["LLMs", "Computer Vision", "NLP", "Model Deployment", "MLOps"],
                years_experience="6+ years",
                personality_traits=["innovative", "research-driven", "practical"],
                communication_style="technical with real-world applications"
            )
        }
    
    def _initialize_formats(self) -> Dict[str, Format]:
        """Initialize format templates"""
        return {
            "code_json": Format(
                output_type=OutputFormat.JSON,
                structure={
                    "files": [
                        {
                            "path": "string",
                            "content": "string",
                            "language": "string",
                            "description": "string"
                        }
                    ],
                    "dependencies": ["string"],
                    "setup_instructions": ["string"],
                    "documentation": "string"
                },
                length_preference="complete implementation",
                include_explanations=True
            ),
            "markdown_docs": Format(
                output_type=OutputFormat.MARKDOWN,
                structure={
                    "Overview": "Brief project summary",
                    "Architecture": "System design details",
                    "Implementation": "Code with explanations",
                    "Testing": "Test cases and strategies",
                    "Deployment": "Deployment instructions",
                    "Documentation": "API docs and usage"
                },
                length_preference="comprehensive",
                include_explanations=True,
                code_style="python"
            ),
            "step_by_step": Format(
                output_type=OutputFormat.STEP_BY_STEP,
                structure={
                    "steps": "Numbered list with sub-steps",
                    "code_examples": "Working code for each step",
                    "explanations": "Why and how for each step"
                },
                length_preference="detailed",
                include_explanations=True
            ),
            "structured_sections": Format(
                output_type=OutputFormat.STRUCTURED_SECTIONS,
                structure={
                    "Problem Analysis": "Detailed analysis of the requirements",
                    "Solution Design": "Architectural decisions and design patterns",
                    "Implementation": "Complete code implementation",
                    "Testing Strategy": "Unit tests, integration tests, and test cases",
                    "Performance Considerations": "Optimization strategies",
                    "Security Measures": "Security best practices applied",
                    "Documentation": "User and developer documentation",
                    "Deployment Guide": "Step-by-step deployment instructions"
                },
                length_preference="comprehensive",
                include_explanations=True
            )
        }
    
    def analyze_project(self, project_description: str) -> Dict[str, Any]:
        """Enhanced project analysis"""
        analysis = {
            "detected_type": self._detect_project_type(project_description),
            "languages": self._extract_languages(project_description),
            "frameworks": self._extract_frameworks(project_description),
            "complexity": self._assess_complexity(project_description),
            "domain": self._identify_domain(project_description),
            "suggested_persona": self._suggest_persona(project_description),
            "recommended_format": self._recommend_format(project_description)
        }
        return analysis
    
    def _detect_project_type(self, description: str) -> str:
        """Detect project type from description"""
        desc_lower = description.lower()
        
        project_types = {
            "web_application": ["web app", "website", "frontend", "ui", "dashboard"],
            "api_service": ["api", "rest", "graphql", "backend", "microservice"],
            "mobile_app": ["mobile", "ios", "android", "flutter", "react native"],
            "desktop_app": ["desktop", "gui", "electron", "pyqt"],
            "data_pipeline": ["etl", "data pipeline", "data processing", "analytics"],
            "ml_model": ["machine learning", "ml", "ai", "neural network", "model"],
            "cli_tool": ["cli", "command line", "terminal", "console"],
            "library": ["library", "package", "sdk", "framework"],
            "database": ["database", "schema", "data model", "sql"]
        }
        
        for ptype, keywords in project_types.items():
            if any(kw in desc_lower for kw in keywords):
                return ptype
        
        return "general_software"
    
    def _extract_languages(self, description: str) -> List[str]:
        """Extract programming languages"""
        languages = []
        desc_lower = description.lower()
        
        language_patterns = {
            "Python": ["python", "py", "django", "flask", "fastapi"],
            "JavaScript": ["javascript", "js", "node", "nodejs", "typescript", "ts"],
            "Java": ["java", "spring", "springboot"],
            "C#": ["c#", "csharp", ".net", "dotnet"],
            "Go": ["golang", "go "],
            "Rust": ["rust"],
            "Ruby": ["ruby", "rails"],
            "PHP": ["php", "laravel"],
            "Swift": ["swift", "ios"],
            "Kotlin": ["kotlin", "android"],
            "SQL": ["sql", "mysql", "postgresql", "sqlite"]
        }
        
        for lang, patterns in language_patterns.items():
            if any(p in desc_lower for p in patterns):
                languages.append(lang)
        
        return languages if languages else ["Auto-detect"]
    
    def _extract_frameworks(self, description: str) -> List[str]:
        """Extract frameworks and libraries"""
        frameworks = []
        desc_lower = description.lower()
        
        framework_patterns = {
            "React": ["react"],
            "Vue": ["vue"],
            "Angular": ["angular"],
            "Django": ["django"],
            "Flask": ["flask"],
            "FastAPI": ["fastapi"],
            "Express": ["express"],
            "Spring": ["spring"],
            "Laravel": ["laravel"],
            "Rails": ["rails", "ruby on rails"],
            "Next.js": ["next", "nextjs"],
            "Nuxt": ["nuxt"],
            "TensorFlow": ["tensorflow"],
            "PyTorch": ["pytorch"],
            "Docker": ["docker"],
            "Kubernetes": ["kubernetes", "k8s"]
        }
        
        for fw, patterns in framework_patterns.items():
            if any(p in desc_lower for p in patterns):
                frameworks.append(fw)
        
        return frameworks if frameworks else ["Auto-detect"]
    
    def _assess_complexity(self, description: str) -> str:
        """Assess project complexity"""
        desc_lower = description.lower()
        word_count = len(description.split())
        
        # Complexity indicators
        complex_indicators = [
            "microservices", "distributed", "scalable", "enterprise",
            "high availability", "fault tolerant", "real-time",
            "machine learning", "ai", "blockchain", "complex"
        ]
        
        medium_indicators = [
            "api", "database", "authentication", "crud",
            "integration", "dashboard", "moderate"
        ]
        
        complex_count = sum(1 for ind in complex_indicators if ind in desc_lower)
        medium_count = sum(1 for ind in medium_indicators if ind in desc_lower)
        
        if complex_count >= 2 or word_count > 300:
            return "high"
        elif medium_count >= 2 or word_count > 150:
            return "medium"
        else:
            return "low"
    
    def _identify_domain(self, description: str) -> str:
        """Identify business domain"""
        desc_lower = description.lower()
        
        domains = {
            "E-commerce": ["shop", "cart", "payment", "order", "product", "checkout"],
            "Finance": ["banking", "payment", "transaction", "finance", "trading"],
            "Healthcare": ["health", "medical", "patient", "clinic", "hospital"],
            "Education": ["learning", "course", "student", "education", "school"],
            "Social Media": ["social", "chat", "message", "post", "follow", "share"],
            "Enterprise": ["crm", "erp", "business", "workflow", "management"],
            "Gaming": ["game", "player", "score", "level"],
            "IoT": ["iot", "sensor", "device", "monitoring"],
            "Analytics": ["analytics", "dashboard", "metrics", "reporting"]
        }
        
        for domain, keywords in domains.items():
            if any(kw in desc_lower for kw in keywords):
                return domain
        
        return "General"
    
    def _suggest_persona(self, description: str) -> str:
        """Suggest best persona based on project"""
        desc_lower = description.lower()
        
        if any(kw in desc_lower for kw in ["api", "backend", "server", "database"]):
            return "backend_developer"
        elif any(kw in desc_lower for kw in ["ui", "frontend", "react", "vue", "angular"]):
            return "frontend_developer"
        elif any(kw in desc_lower for kw in ["mobile", "ios", "android"]):
            return "mobile_developer"
        elif any(kw in desc_lower for kw in ["ml", "ai", "machine learning"]):
            return "ai_engineer"
        elif any(kw in desc_lower for kw in ["devops", "ci/cd", "deployment", "docker"]):
            return "devops_engineer"
        elif any(kw in desc_lower for kw in ["security", "authentication", "encryption"]):
            return "security_expert"
        elif any(kw in desc_lower for kw in ["cloud", "aws", "azure", "gcp"]):
            return "cloud_architect"
        elif any(kw in desc_lower for kw in ["data", "etl", "analytics"]):
            return "data_scientist"
        else:
            return "fullstack_developer"
    
    def _recommend_format(self, description: str) -> str:
        """Recommend output format based on project"""
        desc_lower = description.lower()
        
        if any(kw in desc_lower for kw in ["api", "json", "data"]):
            return "code_json"
        elif any(kw in desc_lower for kw in ["documentation", "guide", "tutorial"]):
            return "markdown_docs"
        elif any(kw in desc_lower for kw in ["step", "how to", "tutorial"]):
            return "step_by_step"
        else:
            return "structured_sections"
    
    def generate_structured_prompt(
        self,
        project_description: str,
        persona: Optional[Persona] = None,
        context: Optional[Context] = None,
        task: Optional[Task] = None,
        format_spec: Optional[Format] = None
    ) -> str:
        """Generate a structured prompt following PCTF framework"""
        
        # Analyze project if components not provided
        analysis = self.analyze_project(project_description)
        
        # Use provided or auto-generate Persona
        if not persona:
            suggested_persona_key = analysis["suggested_persona"]
            persona = self.persona_library.get(
                suggested_persona_key,
                self.persona_library["fullstack_developer"]
            )
        
        # Use provided or auto-generate Context
        if not context:
            context = Context(
                project_type=analysis["detected_type"],
                programming_languages=analysis["languages"],
                frameworks=analysis["frameworks"],
                existing_codebase=False,
                constraints=[
                    "Follow best practices",
                    "Ensure code quality",
                    "Include error handling",
                    "Add documentation"
                ],
                environment="Development",
                team_size="Small team",
                timeline="Standard",
                business_domain=analysis["domain"],
                technical_requirements=[
                    "Scalable architecture",
                    "Secure implementation",
                    "Performance optimized",
                    "Well-tested code"
                ]
            )
        
        # Use provided or auto-generate Task
        if not task:
            task = Task(
                primary_objective=f"Develop a complete {analysis['detected_type']} based on the requirements",
                sub_tasks=[
                    "Analyze requirements and design architecture",
                    "Implement core functionality",
                    "Add error handling and validation",
                    "Write tests",
                    "Create documentation"
                ],
                deliverables=[
                    "Complete source code",
                    "Configuration files",
                    "Documentation",
                    "Test cases",
                    "Deployment instructions"
                ],
                success_criteria=[
                    "All requirements are met",
                    "Code follows best practices",
                    "Comprehensive error handling",
                    "Well-documented",
                    "Production-ready"
                ],
                avoid_list=[
                    "Hardcoded credentials",
                    "Security vulnerabilities",
                    "Poor performance patterns",
                    "Missing error handling"
                ]
            )
        
        # Use provided or auto-generate Format
        if not format_spec:
            recommended_format_key = analysis["recommended_format"]
            format_spec = self.format_templates.get(
                recommended_format_key,
                self.format_templates["structured_sections"]
            )
        
        # Build the structured prompt
        prompt_parts = []
        
        # 1. PERSONA
        prompt_parts.append("# 🎭 PERSONA\n")
        prompt_parts.append(persona.to_prompt())
        prompt_parts.append("\n")
        
        # 2. CONTEXT
        prompt_parts.append("\n# 📋 CONTEXT\n")
        prompt_parts.append(context.to_prompt())
        prompt_parts.append(f"\n**Original Requirements:**\n{project_description}\n")
        
        # 3. TASK
        prompt_parts.append("\n# 🎯 TASK\n")
        prompt_parts.append(task.to_prompt())
        
        # 4. FORMAT
        prompt_parts.append("\n# 📝 FORMAT\n")
        prompt_parts.append(format_spec.to_prompt())
        
        # 5. Additional Instructions
        prompt_parts.append("\n# 📌 ADDITIONAL INSTRUCTIONS\n")
        prompt_parts.append("1. **Think step by step** before implementing\n")
        prompt_parts.append("2. **Explain your reasoning** for important decisions\n")
        prompt_parts.append("3. **Provide complete, working code** that can be run immediately\n")
        prompt_parts.append("4. **Include all necessary imports and dependencies**\n")
        prompt_parts.append("5. **Add helpful comments** explaining complex logic\n")
        prompt_parts.append("6. **Consider edge cases** and handle them appropriately\n")
        prompt_parts.append("7. **Follow the specified format exactly**\n")
        
        # Join all parts into base prompt
        base_prompt = "\n".join(prompt_parts)
        
        # Use Gemini to optimize the prompt if available
        if self.use_gemini and self.gemini_optimizer:
            try:
                print("🤖 Optimizing prompt with Google Gemini AI...")
                
                # First, validate the structure
                validation = self.gemini_optimizer.validate_prompt_structure(base_prompt)
                
                # Optimize the prompt
                optimization_result = self.gemini_optimizer.optimize_prompt(
                    base_prompt, 
                    optimization_goal="clarity and effectiveness"
                )
                
                # Use optimized version if successful
                if optimization_result.get("effectiveness_score", 0) > 70:
                    optimized_prompt = optimization_result["optimized_prompt"]
                    
                    # Add metadata about optimization
                    metadata = "\n\n---\n## 🤖 AI Optimization Applied\n"
                    metadata += f"**Effectiveness Score:** {optimization_result.get('effectiveness_score', 'N/A')}/100\n"
                    
                    if optimization_result.get("improvements_made"):
                        metadata += "**Improvements Made:**\n"
                        for improvement in optimization_result["improvements_made"]:
                            metadata += f"- {improvement}\n"
                    
                    return optimized_prompt + metadata
                else:
                    return base_prompt
                    
            except Exception as e:
                print(f"Warning: Could not optimize with Gemini: {e}")
                return base_prompt
        
        return base_prompt
    
    def create_custom_prompt(
        self,
        role: str,
        context_info: Dict[str, Any],
        task_description: str,
        output_format: str
    ) -> str:
        """Create a custom prompt with user-specified PCTF components"""
        
        # Create custom Persona
        custom_persona = Persona(
            role=role,
            expertise_level=ExpertiseLevel.EXPERT,
            specializations=context_info.get("specializations", []),
            years_experience=context_info.get("experience", "10+ years"),
            personality_traits=context_info.get("traits", ["professional", "thorough"]),
            communication_style=context_info.get("style", "clear and technical")
        )
        
        # Create custom Context
        custom_context = Context(
            project_type=context_info.get("project_type", "software"),
            programming_languages=context_info.get("languages", ["Auto-detect"]),
            frameworks=context_info.get("frameworks", ["Auto-detect"]),
            existing_codebase=context_info.get("existing_code", False),
            constraints=context_info.get("constraints", []),
            environment=context_info.get("environment", "Production"),
            team_size=context_info.get("team_size", "Medium"),
            timeline=context_info.get("timeline", "Standard"),
            business_domain=context_info.get("domain", "General"),
            technical_requirements=context_info.get("requirements", [])
        )
        
        # Create custom Task
        custom_task = Task(
            primary_objective=task_description,
            sub_tasks=context_info.get("sub_tasks", []),
            deliverables=context_info.get("deliverables", ["Complete solution"]),
            success_criteria=context_info.get("success_criteria", ["Meets all requirements"]),
            avoid_list=context_info.get("avoid", [])
        )
        
        # Create custom Format
        format_map = {
            "json": OutputFormat.JSON,
            "markdown": OutputFormat.MARKDOWN,
            "step-by-step": OutputFormat.STEP_BY_STEP,
            "structured": OutputFormat.STRUCTURED_SECTIONS
        }
        
        custom_format = Format(
            output_type=format_map.get(output_format.lower(), OutputFormat.STRUCTURED_SECTIONS),
            structure=context_info.get("structure", {}),
            examples=context_info.get("examples", []),
            length_preference=context_info.get("length", "comprehensive"),
            include_explanations=context_info.get("explanations", True),
            code_style=context_info.get("code_style", None)
        )
        
        return self.generate_structured_prompt(
            project_description=task_description,
            persona=custom_persona,
            context=custom_context,
            task=custom_task,
            format_spec=custom_format
        )
