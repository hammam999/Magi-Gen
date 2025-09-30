"""
Rules and Workflow Generator Agent
Generates professional project-specific rules and workflows using Gemini Flash
"""

import json
import os
from typing import Dict, List, Optional, Tuple
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class RulesWorkflowGenerator:
    """Agent for generating project-specific rules and workflows"""
    
    def __init__(self):
        """Initialize the generator with Gemini Flash model"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        self.templates = self._load_templates()
    
    def _load_templates(self) -> Dict[str, str]:
        """Load professional templates for different project types"""
        return {
            "web_app": self._get_web_app_template(),
            "mobile_app": self._get_mobile_app_template(),
            "api_service": self._get_api_service_template(),
            "ml_project": self._get_ml_project_template(),
            "desktop_app": self._get_desktop_app_template(),
            "cli_tool": self._get_cli_tool_template(),
            "library": self._get_library_template(),
            "data_pipeline": self._get_data_pipeline_template()
        }
    
    def generate_rules(self, project_plan: str, project_type: str = "auto") -> Dict[str, str]:
        """
        Generate comprehensive rules files for the project
        
        Args:
            project_plan: The project plan description
            project_type: Type of project (auto-detect if "auto")
            
        Returns:
            Dictionary containing different rule files
        """
        if project_type == "auto":
            project_type = self._detect_project_type(project_plan)
        
        prompt = f"""
        Based on the following project plan, generate comprehensive and professional rules files
        that will guide AI assistants in developing this project effectively.
        
        Project Type: {project_type}
        Project Plan:
        {project_plan}
        
        Generate the following rule files:
        1. Global Rules - General coding standards and practices
        2. Architecture Rules - System design and structure guidelines
        3. Code Style Rules - Language-specific style guidelines
        4. Testing Rules - Testing standards and requirements
        5. Documentation Rules - Documentation standards
        
        Format each rule file in markdown with clear sections and bullet points.
        Use XML tags where appropriate for better organization.
        Include specific instructions for:
        - Project context and objectives
        - Technology stack and dependencies
        - Code organization and file structure
        - Naming conventions
        - Error handling patterns
        - Security best practices
        - Performance considerations
        
        Return as JSON with keys: global_rules, architecture_rules, code_style_rules, testing_rules, documentation_rules
        """
        
        try:
            response = self.model.generate_content(prompt)
            # Parse the response and extract JSON
            rules_json = self._extract_json_from_response(response.text)
            return rules_json
        except Exception as e:
            print(f"Error generating rules: {e}")
            return self._get_default_rules(project_type)
    
    def generate_workflows(self, project_plan: str, project_type: str = "auto") -> Dict[str, str]:
        """
        Generate comprehensive workflows for the project
        
        Args:
            project_plan: The project plan description
            project_type: Type of project (auto-detect if "auto")
            
        Returns:
            Dictionary containing different workflow files
        """
        if project_type == "auto":
            project_type = self._detect_project_type(project_plan)
        
        prompt = f"""
        Based on the following project plan, generate comprehensive and professional workflows
        that will automate repetitive tasks and guide development processes.
        
        Project Type: {project_type}
        Project Plan:
        {project_plan}
        
        Generate the following workflows:
        1. Setup Workflow - Initial project setup and configuration
        2. Development Workflow - Daily development tasks
        3. Testing Workflow - Running tests and quality checks
        4. Deployment Workflow - Building and deploying the project
        5. Maintenance Workflow - Updates and maintenance tasks
        6. Feature Workflow - Adding new features
        7. Debug Workflow - Debugging and troubleshooting
        8. Release Workflow - Preparing and creating releases
        
        Each workflow should include:
        - Title and description
        - Prerequisites
        - Step-by-step instructions
        - Commands to execute
        - Expected outcomes
        - Error handling steps
        
        Format each workflow in markdown with numbered steps.
        Include specific commands and scripts where applicable.
        
        Return as JSON with keys: setup_workflow, development_workflow, testing_workflow, 
        deployment_workflow, maintenance_workflow, feature_workflow, debug_workflow, release_workflow
        """
        
        try:
            response = self.model.generate_content(prompt)
            # Parse the response and extract JSON
            workflows_json = self._extract_json_from_response(response.text)
            return workflows_json
        except Exception as e:
            print(f"Error generating workflows: {e}")
            return self._get_default_workflows(project_type)
    
    def _detect_project_type(self, project_plan: str) -> str:
        """Auto-detect the project type from the plan"""
        prompt = f"""
        Analyze the following project plan and determine the most appropriate project type.
        Choose from: web_app, mobile_app, api_service, ml_project, desktop_app, cli_tool, library, data_pipeline
        
        Project Plan:
        {project_plan}
        
        Return only the project type as a single word.
        """
        
        try:
            response = self.model.generate_content(prompt)
            project_type = response.text.strip().lower()
            if project_type in self.templates:
                return project_type
        except:
            pass
        
        return "web_app"  # Default fallback
    
    def _extract_json_from_response(self, response_text: str) -> Dict:
        """Extract JSON from model response"""
        try:
            # Try to find JSON in the response
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        
        # Parse structured text response
        result = {}
        current_key = None
        current_content = []
        
        for line in response_text.split('\n'):
            if any(keyword in line.lower() for keyword in ['rules:', 'workflow:', '##', '###']):
                if current_key and current_content:
                    result[current_key] = '\n'.join(current_content)
                # Extract key from the line
                for key_type in ['global_rules', 'architecture_rules', 'code_style_rules', 
                               'testing_rules', 'documentation_rules', 'setup_workflow',
                               'development_workflow', 'testing_workflow', 'deployment_workflow',
                               'maintenance_workflow', 'feature_workflow', 'debug_workflow', 
                               'release_workflow']:
                    if key_type.replace('_', ' ').lower() in line.lower():
                        current_key = key_type
                        current_content = []
                        break
            elif current_key:
                current_content.append(line)
        
        if current_key and current_content:
            result[current_key] = '\n'.join(current_content)
        
        return result
    
    def _get_web_app_template(self) -> str:
        """Template for web application projects"""
        return """
# Web Application Project Template

## Project Context
- Modern web application with responsive UI
- RESTful API backend
- Database integration
- User authentication and authorization

## Technology Stack
- Frontend: React/Vue/Angular
- Backend: Node.js/Python/Java
- Database: PostgreSQL/MongoDB
- Deployment: Docker/Kubernetes

## Code Organization
```
project/
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── utils/
│   │   └── styles/
│   └── public/
├── backend/
│   ├── src/
│   │   ├── controllers/
│   │   ├── models/
│   │   ├── services/
│   │   └── middleware/
│   └── tests/
└── docker/
```
"""
    
    def _get_mobile_app_template(self) -> str:
        """Template for mobile application projects"""
        return """
# Mobile Application Project Template

## Project Context
- Cross-platform mobile application
- Native performance optimization
- Offline capabilities
- Push notifications

## Technology Stack
- Framework: React Native/Flutter/Ionic
- State Management: Redux/MobX/Provider
- Backend: Firebase/Custom API
- Testing: Jest/Detox
"""
    
    def _get_api_service_template(self) -> str:
        """Template for API service projects"""
        return """
# API Service Project Template

## Project Context
- RESTful/GraphQL API service
- Microservices architecture
- API versioning
- Rate limiting and caching

## Technology Stack
- Framework: Express/FastAPI/Spring Boot
- Database: PostgreSQL/MongoDB
- Cache: Redis
- Documentation: Swagger/GraphQL Playground
"""
    
    def _get_ml_project_template(self) -> str:
        """Template for machine learning projects"""
        return """
# Machine Learning Project Template

## Project Context
- Data preprocessing pipeline
- Model training and evaluation
- Model deployment and serving
- Performance monitoring

## Technology Stack
- Framework: TensorFlow/PyTorch/Scikit-learn
- Data Processing: Pandas/NumPy
- Deployment: MLflow/Kubeflow
- Monitoring: Tensorboard/Weights & Biases
"""
    
    def _get_desktop_app_template(self) -> str:
        """Template for desktop application projects"""
        return """
# Desktop Application Project Template

## Project Context
- Cross-platform desktop application
- Native OS integration
- Local data storage
- Auto-update functionality

## Technology Stack
- Framework: Electron/PyQt/JavaFX
- Build Tools: webpack/PyInstaller
- Testing: Spectron/pytest
"""
    
    def _get_cli_tool_template(self) -> str:
        """Template for CLI tool projects"""
        return """
# CLI Tool Project Template

## Project Context
- Command-line interface tool
- Cross-platform compatibility
- Configuration management
- Plugin system

## Technology Stack
- Language: Python/Go/Rust
- CLI Framework: Click/Cobra/Clap
- Distribution: pip/brew/snap
"""
    
    def _get_library_template(self) -> str:
        """Template for library projects"""
        return """
# Library Project Template

## Project Context
- Reusable library/package
- API design and documentation
- Backward compatibility
- Version management

## Technology Stack
- Language: TypeScript/Python/Java
- Build: webpack/setuptools/Maven
- Documentation: TypeDoc/Sphinx/Javadoc
"""
    
    def _get_data_pipeline_template(self) -> str:
        """Template for data pipeline projects"""
        return """
# Data Pipeline Project Template

## Project Context
- ETL/ELT data pipeline
- Real-time data processing
- Data quality monitoring
- Scalable architecture

## Technology Stack
- Processing: Apache Spark/Beam
- Orchestration: Airflow/Prefect
- Storage: S3/HDFS/Data Lake
- Monitoring: Prometheus/Grafana
"""
    
    def _get_default_rules(self, project_type: str) -> Dict[str, str]:
        """Get default rules based on project type"""
        base_rules = {
            "global_rules": f"""
# Global Development Rules

## Project Type: {project_type}

### General Guidelines
- Write clean, maintainable, and well-documented code
- Follow SOLID principles and design patterns
- Implement comprehensive error handling
- Write unit tests for all business logic
- Use meaningful variable and function names
- Keep functions small and focused
- Avoid code duplication

### Git Workflow
- Use descriptive commit messages
- Follow conventional commits format
- Create feature branches for new work
- Review code before merging

### Security
- Never hardcode secrets or credentials
- Validate all user inputs
- Use HTTPS for all communications
- Implement proper authentication and authorization
""",
            "architecture_rules": self.templates.get(project_type, ""),
            "code_style_rules": """
# Code Style Rules

## Formatting
- Use consistent indentation (4 spaces)
- Maximum line length: 100 characters
- Add blank lines between logical sections
- Use consistent naming conventions

## Comments
- Write self-documenting code
- Add comments for complex logic
- Include docstrings for all functions
- Keep comments up to date
""",
            "testing_rules": """
# Testing Rules

## Test Coverage
- Minimum 80% code coverage
- Write unit tests for all functions
- Include integration tests
- Add end-to-end tests for critical paths

## Test Structure
- Follow AAA pattern (Arrange, Act, Assert)
- Use descriptive test names
- Mock external dependencies
- Test edge cases and error conditions
""",
            "documentation_rules": """
# Documentation Rules

## Code Documentation
- Add docstrings to all modules, classes, and functions
- Include parameter descriptions and return types
- Document exceptions and side effects
- Add usage examples for complex functions

## Project Documentation
- Maintain up-to-date README
- Include installation instructions
- Document API endpoints
- Add architecture diagrams
"""
        }
        return base_rules
    
    def _get_default_workflows(self, project_type: str) -> Dict[str, str]:
        """Get default workflows based on project type"""
        return {
            "setup_workflow": f"""
# Setup Workflow

## Description
Initial setup and configuration for {project_type} project

## Steps

1. **Clone Repository**
   ```bash
   git clone <repository-url>
   cd <project-directory>
   ```

2. **Install Dependencies**
   ```bash
   # Python projects
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   pip install -r requirements.txt
   
   # Node.js projects
   npm install
   ```

3. **Configure Environment**
   - Copy `.env.example` to `.env`
   - Update environment variables
   - Configure database connection

4. **Initialize Database**
   ```bash
   # Run migrations
   python manage.py migrate  # Django
   alembic upgrade head      # SQLAlchemy
   ```

5. **Verify Setup**
   - Run tests to ensure setup is correct
   - Start development server
   - Check application runs without errors
""",
            "development_workflow": """
# Development Workflow

## Description
Daily development tasks and best practices

## Steps

1. **Start Development Environment**
   - Activate virtual environment
   - Start database services
   - Launch development server

2. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Implement Feature**
   - Write code following project guidelines
   - Add necessary tests
   - Update documentation

4. **Run Tests Locally**
   ```bash
   pytest  # Python
   npm test  # JavaScript
   ```

5. **Commit Changes**
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

6. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   ```
""",
            "testing_workflow": """
# Testing Workflow

## Description
Comprehensive testing procedures

## Steps

1. **Run Unit Tests**
   ```bash
   pytest tests/unit
   ```

2. **Run Integration Tests**
   ```bash
   pytest tests/integration
   ```

3. **Check Code Coverage**
   ```bash
   pytest --cov=src --cov-report=html
   ```

4. **Run Linting**
   ```bash
   flake8 src/
   black --check src/
   ```

5. **Run Security Checks**
   ```bash
   bandit -r src/
   safety check
   ```
""",
            "deployment_workflow": """
# Deployment Workflow

## Description
Build and deploy the application

## Steps

1. **Pre-deployment Checks**
   - Ensure all tests pass
   - Review configuration
   - Backup database

2. **Build Application**
   ```bash
   npm run build  # Frontend
   docker build -t app:latest .
   ```

3. **Run Deployment**
   ```bash
   docker-compose up -d
   kubectl apply -f k8s/
   ```

4. **Post-deployment Verification**
   - Check application health
   - Verify all services running
   - Test critical functionality

5. **Monitor Deployment**
   - Check logs for errors
   - Monitor performance metrics
   - Set up alerts
""",
            "maintenance_workflow": """
# Maintenance Workflow

## Description
Regular maintenance and updates

## Steps

1. **Update Dependencies**
   ```bash
   pip list --outdated
   pip-upgrade --auto
   ```

2. **Security Updates**
   - Review security advisories
   - Update vulnerable packages
   - Run security scans

3. **Database Maintenance**
   - Backup database
   - Optimize tables
   - Clean old data

4. **Performance Review**
   - Analyze slow queries
   - Review resource usage
   - Optimize bottlenecks
""",
            "feature_workflow": """
# Feature Addition Workflow

## Description
Steps for adding new features

## Steps

1. **Requirements Analysis**
   - Review feature requirements
   - Create technical specification
   - Identify dependencies

2. **Design Phase**
   - Create architecture diagram
   - Design database schema
   - Plan API endpoints

3. **Implementation**
   - Create feature branch
   - Implement backend logic
   - Build frontend components
   - Add tests

4. **Review and Testing**
   - Code review
   - QA testing
   - User acceptance testing

5. **Documentation**
   - Update API documentation
   - Add user guide
   - Update changelog
""",
            "debug_workflow": """
# Debug Workflow

## Description
Systematic debugging process

## Steps

1. **Reproduce Issue**
   - Gather error details
   - Identify steps to reproduce
   - Confirm issue exists

2. **Investigate**
   - Check logs
   - Review recent changes
   - Use debugging tools

3. **Isolate Problem**
   - Create minimal test case
   - Test components separately
   - Identify root cause

4. **Fix and Verify**
   - Implement fix
   - Test fix thoroughly
   - Check for side effects

5. **Document**
   - Add test for bug
   - Update documentation
   - Create post-mortem if needed
""",
            "release_workflow": """
# Release Workflow

## Description
Process for creating new releases

## Steps

1. **Pre-release Preparation**
   - Update version number
   - Update changelog
   - Run full test suite

2. **Create Release Branch**
   ```bash
   git checkout -b release/v1.0.0
   ```

3. **Final Testing**
   - Deploy to staging
   - Run acceptance tests
   - Performance testing

4. **Create Release**
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

5. **Deploy to Production**
   - Deploy release
   - Monitor deployment
   - Verify functionality

6. **Post-release**
   - Announce release
   - Update documentation
   - Archive release artifacts
"""
        }
        return workflows
    
    def save_rules(self, rules: Dict[str, str], output_dir: Path) -> List[str]:
        """Save rules to files"""
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        saved_files = []
        for rule_name, content in rules.items():
            file_path = output_dir / f"{rule_name}.md"
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            saved_files.append(str(file_path))
        
        return saved_files
    
    def save_workflows(self, workflows: Dict[str, str], output_dir: Path) -> List[str]:
        """Save workflows to files"""
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        saved_files = []
        for workflow_name, content in workflows.items():
            file_path = output_dir / f"{workflow_name}.md"
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            saved_files.append(str(file_path))
        
        return saved_files
