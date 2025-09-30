"""
Enhanced Multi-Agent System with direct Gemini API integration
"""

import os
import json
import re
from typing import Dict, List, Callable, Optional
import google.generativeai as genai
from dataclasses import dataclass
from enum import Enum

from memory.vector_store import VectorStore
from utils.logger import get_logger

logger = get_logger(__name__)


class AgentRole(Enum):
    PLANNER = "planner"
    GENERATOR = "generator"
    CRITIC = "critic"


@dataclass
class AgentMessage:
    role: AgentRole
    content: str
    iteration: int = 0


class GeminiAgentSystem:
    """Enhanced multi-agent system using Gemini API directly"""
    
    def __init__(self, progress_callback: Optional[Callable] = None, use_memory: bool = True):
        self.progress_callback = progress_callback
        self.api_key = os.getenv("GEMINI_API_KEY")
        
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
            
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Initialize memory system if enabled
        self.use_memory = use_memory
        if self.use_memory:
            self.vector_store = VectorStore()
        
        # Store conversation history
        self.conversation_history = []
        self.generated_files = {}
        
    def process_plan(self, plan_text: str) -> Dict[str, str]:
        """Process a project plan through the multi-agent system"""
        
        try:
            self._emit_progress("🚀 Starting plan processing with the agent system...")
            
            # Step 1: Planning Phase
            structured_plan = self._planning_phase(plan_text)
            
            # Step 2: Generation Phase
            generated_content = self._generation_phase(structured_plan, plan_text)
            
            # Step 3: Critique and Refinement Loop
            final_files = self._refinement_loop(generated_content)
            
            # Step 4: Store in memory if enabled
            if self.use_memory and final_files:
                self.vector_store.add_memory(plan_text, final_files)
                self._emit_progress("💾 Saved results to memory")
            
            self._emit_progress("✅ Plan processing completed successfully")
            return final_files
            
        except Exception as e:
            logger.error(f"Error in agent system: {e}")
            self._emit_progress(f"❌ Error: {str(e)}")
            raise
            
    def _planning_phase(self, plan_text: str) -> Dict:
        """Planning phase: Analyze and structure the project plan"""
        
        self._emit_progress("📋 Planning Phase: Analyzing and structuring the plan...")
        
        # Search for similar projects if memory is enabled
        examples = ""
        if self.use_memory:
            similar_projects = self.vector_store.search_similar(plan_text, k=2)
            if similar_projects:
                self._emit_progress(f"🧠 Found {len(similar_projects)} similar projects in memory")
                examples = self._format_examples(similar_projects)
        
        prompt = f"""You are a Planning Agent analyzing a project plan to structure it for Task-Magic format.

{examples}

Analyze this project plan and create a structured breakdown:

PROJECT PLAN:
{plan_text}

Provide a JSON structure with:
{{
  "project_name": "...",
  "overview": "Brief project description",
  "features": [
    {{
      "name": "feature_name",
      "description": "...",
      "priority": "high/medium/low",
      "tasks": [
        {{
          "id": "task001",
          "title": "...",
          "description": "...",
          "priority": "high/medium/low",
          "dependencies": []
        }}
      ]
    }}
  ]
}}

Be thorough and create actionable, specific tasks."""

        response = self.model.generate_content(prompt)
        
        # Extract JSON from response
        json_match = re.search(r'\{[\s\S]*\}', response.text)
        if json_match:
            structured_plan = json.loads(json_match.group())
            self._emit_progress(f"✅ Plan analyzed: {len(structured_plan.get('features', []))} features")
            return structured_plan
        else:
            # Fallback to basic structure
            return {
                "project_name": "Project",
                "overview": plan_text[:200],
                "features": []
            }
            
    def _generation_phase(self, structured_plan: Dict, original_plan: str) -> Dict[str, str]:
        """Generation phase: Create Task-Magic files"""
        
        self._emit_progress("📝 Generation Phase: Creating Task-Magic files...")
        
        files = {}
        
        # Generate PLAN.md
        files['.ai/plans/PLAN.md'] = self._generate_plan_md(structured_plan)
        
        # Generate feature plans and tasks
        all_tasks = []
        for feature in structured_plan.get('features', []):
            # Generate feature plan
            feature_file = f".ai/plans/features/{feature['name'].lower().replace(' ', '-')}-plan.md"
            files[feature_file] = self._generate_feature_plan(feature)
            
            # Generate task files
            for task in feature.get('tasks', []):
                task_file = f".ai/tasks/{task['id']}_description.md"
                files[task_file] = self._generate_task_file(task)
                all_tasks.append(task)
                
        # Generate TASKS.md
        files['.ai/TASKS.md'] = self._generate_tasks_md(all_tasks)
        
        # Generate memory structure
        files['.ai/memory/TASKS_LOG.md'] = "# Tasks Log\n\n## Archive\n_No archived tasks yet_\n"
        files['.ai/memory/PLANS_LOG.md'] = f"# Plans Log\n\n## Initial Plan\n{original_plan[:500]}...\n"
        
        self._emit_progress(f"✅ Generated {len(files)} files")
        return files
        
    def _refinement_loop(self, files: Dict[str, str], max_iterations: int = 3) -> Dict[str, str]:
        """Critique and refinement loop"""
        
        self._emit_progress("🔄 Refinement Phase: Reviewing and improving files...")
        
        for iteration in range(max_iterations):
            self._emit_progress(f"🔍 Iteration {iteration + 1}/{max_iterations}")
            
            # Get critique
            critique = self._get_critique(files)
            
            if "APPROVED" in critique:
                self._emit_progress("✅ All files approved")
                break
                
            # Apply improvements
            files = self._apply_improvements(files, critique)
            
        return files
        
    def _get_critique(self, files: Dict[str, str]) -> str:
        """Get critique for generated files"""
        
        files_text = "\n\n".join([f"FILE: {path}\n{content}" for path, content in files.items()])
        
        prompt = f"""You are a Quality Assurance Agent reviewing Task-Magic files.

Review these files for:
1. Correct Task-Magic format
2. Logical consistency
3. Complete information
4. Valid dependencies
5. Clear descriptions

FILES:
{files_text[:8000]}  # Limit to avoid token limits

Provide specific feedback or respond "APPROVED" if all checks pass."""

        response = self.model.generate_content(prompt)
        return response.text
        
    def _apply_improvements(self, files: Dict[str, str], critique: str) -> Dict[str, str]:
        """Apply improvements based on critique"""
        
        prompt = f"""Based on this critique, improve the Task-Magic files:

CRITIQUE:
{critique}

CURRENT FILES:
{self._format_files_summary(files)}

Generate the improved content for files that need changes.
Prefix each file with "FILE: path/to/file.md" """

        response = self.model.generate_content(prompt)
        
        # Parse improved files
        improved_files = self._parse_files_from_response(response.text)
        
        # Merge improvements
        for path, content in improved_files.items():
            files[path] = content
            
        return files
        
    def _generate_plan_md(self, structured_plan: Dict) -> str:
        """Generate PLAN.md content"""
        
        features_list = "\n".join([
            f"- [{f['name']}](features/{f['name'].lower().replace(' ', '-')}-plan.md)"
            for f in structured_plan.get('features', [])
        ])
        
        return f"""# {structured_plan.get('project_name', 'Project')}

## Overview
{structured_plan.get('overview', 'Project overview')}

## Features
{features_list}

## Project Structure
```
.ai/
├── plans/
│   ├── PLAN.md
│   └── features/
├── tasks/
├── memory/
└── TASKS.md
```

## Status
- Total Features: {len(structured_plan.get('features', []))}
- Status: Planning
"""
        
    def _generate_feature_plan(self, feature: Dict) -> str:
        """Generate feature plan content"""
        
        tasks_list = "\n".join([
            f"- {t['id']}: {t['title']}"
            for t in feature.get('tasks', [])
        ])
        
        return f"""# Feature: {feature['name']}

## Description
{feature['description']}

## Priority
{feature.get('priority', 'medium')}

## Tasks
{tasks_list}

## Dependencies
_To be determined_

## Success Criteria
_To be defined_
"""
        
    def _generate_task_file(self, task: Dict) -> str:
        """Generate task file content"""
        
        deps = ", ".join(task.get('dependencies', [])) or "none"
        
        return f"""---
status: pending
priority: {task.get('priority', 'medium')}
dependencies: [{deps}]
---

# {task['title']}

## Description
{task['description']}

## Implementation Steps
1. Analyze requirements
2. Design solution
3. Implement
4. Test
5. Document

## Test Plan
- Unit tests
- Integration tests
- User acceptance

## Notes
_None_
"""
        
    def _generate_tasks_md(self, tasks: List[Dict]) -> str:
        """Generate TASKS.md content"""
        
        high_tasks = [t for t in tasks if t.get('priority') == 'high']
        medium_tasks = [t for t in tasks if t.get('priority') == 'medium']
        low_tasks = [t for t in tasks if t.get('priority') == 'low']
        
        def format_task_list(tasks):
            return "\n".join([f"- [ ] {t['id']}: {t['title']}" for t in tasks])
        
        return f"""# Task Checklist

## High Priority
{format_task_list(high_tasks) or "_None_"}

## Medium Priority
{format_task_list(medium_tasks) or "_None_"}

## Low Priority
{format_task_list(low_tasks) or "_None_"}

## Completed
_None_

---
Total Tasks: {len(tasks)}
"""
        
    def _parse_files_from_response(self, response: str) -> Dict[str, str]:
        """Parse files from LLM response"""
        
        files = {}
        current_file = None
        current_content = []
        
        for line in response.split('\n'):
            if line.startswith('FILE:'):
                # Save previous file
                if current_file and current_content:
                    files[current_file] = '\n'.join(current_content)
                    
                # Start new file
                current_file = line.replace('FILE:', '').strip()
                current_content = []
            elif current_file:
                current_content.append(line)
                
        # Save last file
        if current_file and current_content:
            files[current_file] = '\n'.join(current_content)
            
        return files
        
    def _format_examples(self, similar_projects: List[Dict]) -> str:
        """Format similar projects as examples"""
        
        if not similar_projects:
            return ""
            
        examples = "Here are similar successful projects for reference:\n\n"
        
        for proj in similar_projects[:2]:
            plan_md = proj['generated_files'].get('.ai/plans/PLAN.md', '')
            if plan_md:
                examples += f"EXAMPLE:\n{plan_md[:500]}...\n\n"
                
        return examples
        
    def _format_files_summary(self, files: Dict[str, str]) -> str:
        """Format files summary for prompts"""
        
        summary = []
        for path, content in files.items():
            summary.append(f"{path}: {len(content)} characters")
            
        return "\n".join(summary)
        
    def _emit_progress(self, message: str):
        """Emit progress update"""
        
        if self.progress_callback:
            self.progress_callback(message)
        logger.info(message)
