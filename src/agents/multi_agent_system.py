"""
Multi-Agent System for Task-Magic generation
Uses Gemini API with multi-agent conversation pattern
"""

import os
import json
import logging
from typing import Dict, List, Optional, Callable
import re
import google.generativeai as genai

try:
    from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
    from autogen_agentchat.teams import RoundRobinGroupChat
    from autogen_core.models import ChatCompletionClient
except ImportError as e:
    # Fallback - use direct Gemini integration
    AssistantAgent = None
    UserProxyAgent = None
    RoundRobinGroupChat = None
    ChatCompletionClient = None

from utils.logger import get_logger
from memory.vector_store import VectorStore
from agents.prompts import (
    PLANNER_SYSTEM_PROMPT,
    GENERATOR_SYSTEM_PROMPT,
    CRITIC_SYSTEM_PROMPT
)

logger = get_logger(__name__)


class MultiAgentSystem:
    """Multi-agent system for generating Task-Magic files"""
    
    def __init__(self, progress_callback: Optional[Callable] = None, use_memory: bool = True):
        self.progress_callback = progress_callback
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.generated_files = {}
        
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        # Initialize memory system
        self.use_memory = use_memory
        if self.use_memory:
            try:
                self.vector_store = VectorStore()
            except Exception as e:
                logger.warning(f"Failed to initialize vector store: {e}")
                self.use_memory = False
        
        # Configure LLM settings for Gemini
        self.llm_config = {
            "config_list": [{
                "model": "gemini-2.0-flash-exp",
                "api_key": self.api_key,
                "api_type": "google",
                "temperature": 0.7,
                "top_p": 0.95,
                "max_tokens": 4096,
            }],
            "timeout": 120,
        }
        
        # Initialize agents
        self._init_agents()
        
    def _init_agents(self):
        """Initialize all agents in the system"""
        
        if AssistantAgent is None:
            # Fallback to direct Gemini integration
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
            self.use_autogen = False
            logger.info("Using direct Gemini integration (AutoGen not available)")
        else:
            # Use AutoGen with proper model client
            try:
                # Create a basic model client configuration
                model_config = {
                    "model": "gemini-2.0-flash-exp",
                    "api_key": self.api_key,
                    "temperature": 0.7,
                    "max_tokens": 4096
                }
                
                # Planner Agent - Analyzes and structures the plan
                self.planner_agent = AssistantAgent(
                    name="Planner",
                    system_message=PLANNER_SYSTEM_PROMPT
                )
                
                # Generator Agent - Creates the actual files
                self.generator_agent = AssistantAgent(
                    name="Generator", 
                    system_message=GENERATOR_SYSTEM_PROMPT
                )
                
                # Critic Agent - Reviews and suggests improvements
                self.critic_agent = AssistantAgent(
                    name="Critic",
                    system_message=CRITIC_SYSTEM_PROMPT
                )
                
                # User Proxy Agent - Manages the conversation flow
                self.user_proxy = UserProxyAgent(
                    name="UserProxy"
                )
                
                # Create round-robin group chat with all agents
                self.group_chat = RoundRobinGroupChat(
                    participants=[self.planner_agent, self.generator_agent, self.critic_agent]
                )
                
                self.use_autogen = True
                logger.info("Using AutoGen multi-agent system")
                
            except Exception as e:
                logger.warning(f"Failed to initialize AutoGen: {e}, falling back to direct Gemini")
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
                self.use_autogen = False
        
    def process_plan(self, plan_text: str) -> Dict[str, str]:
        """Process a project plan and generate Task-Magic files"""
        
        try:
            self._emit_progress("🎯 Starting plan processing...")
            
            # Search for similar projects if memory is enabled
            examples = ""
            if self.use_memory:
                try:
                    similar_projects = self.vector_store.search_similar(plan_text, k=2)
                    if similar_projects:
                        self._emit_progress(f"🧠 Found {len(similar_projects)} similar projects in memory")
                        examples = self._format_examples(similar_projects)
                except Exception as e:
                    logger.warning(f"Failed to search memory: {e}")
                    self._emit_progress("⚠️ Could not search memory, continuing without it")
            
            # Start the conversation with RAG-enhanced prompt
            initial_message = f"""
            Generate a complete Task-Magic file structure for this project.
            
            {examples}
            
            PROJECT PLAN:
            {plan_text}
            
            IMPORTANT: Generate each file in this exact format:
            ```filename
            content
            ```
            
            Required files (generate ALL of these):
            
            1. ```.ai/plans/PLAN.md
            # Project Name
            Project overview and description...
            ## Features
            - Feature 1
            - Feature 2
            ```
            
            2. ```.ai/plans/features/feature1-plan.md
            # Feature 1 Plan
            Detailed feature description...
            ```
            
            3. ```.ai/tasks/task001_description.md
            ---
            status: pending
            priority: high
            dependencies: []
            ---
            # Task Title
            Task description...
            ```
            
            Generate at least:
            - 1 PLAN.md file
            - 2-3 feature plan files
            - 5-10 task files
            - 1 TASKS.md checklist
            
            Each file MUST be wrapped in triple backticks with the exact filename!
            """
            
            if self.use_autogen:
                # Run the group chat conversation
                import asyncio
                result = asyncio.run(self.group_chat.run(
                    task=initial_message,
                    termination_condition=lambda messages: len(messages) >= 6  # Allow 2 rounds per agent
                ))
                
                # Extract generated files from conversation
                self._extract_files_from_result(result)
            else:
                # Use direct Gemini integration with multi-agent simulation
                self._simulate_multi_agent_conversation(initial_message)
            
            # Store successful generation in memory
            if self.use_memory and self.generated_files:
                try:
                    self.vector_store.add_memory(plan_text, self.generated_files)
                    self._emit_progress("💾 Saved results to memory")
                except Exception as e:
                    logger.warning(f"Failed to save to memory: {e}")
                    self._emit_progress("⚠️ Could not save results to memory")
            
            self._emit_progress("✅ Plan processing completed")
            return self.generated_files
            
        except Exception as e:
            logger.error(f"Error in multi-agent processing: {e}")
            self._emit_progress(f"❌ Error: {str(e)}")
            raise
            
    def _extract_files_from_result(self, result):
        """Extract file contents from the conversation result"""
        
        # Get all messages from the result
        messages = result.messages if hasattr(result, 'messages') else []
        
        for message in messages:
            content = message.content if hasattr(message, 'content') else str(message)
            
            # Look for file blocks in the format:
            # ```filename
            # content
            # ```
            file_pattern = r'```(\S+)\n(.*?)\n```'
            matches = re.findall(file_pattern, content, re.DOTALL)
            
            for filename, file_content in matches:
                # Clean up the filename and content
                filename = filename.strip()
                file_content = file_content.strip()
                
                if filename and file_content:
                    self.generated_files[filename] = file_content
                    self._emit_progress(f"📄 Extracted file: {filename}")
        
        self._emit_progress(f"📦 Extracted {len(self.generated_files)} files")
    
    def _simulate_multi_agent_conversation(self, initial_message: str):
        """Simulate multi-agent conversation using direct Gemini calls"""
        
        # Agent roles and their specialized prompts
        agents = [
            ("Planner", PLANNER_SYSTEM_PROMPT),
            ("Generator", GENERATOR_SYSTEM_PROMPT), 
            ("Critic", CRITIC_SYSTEM_PROMPT)
        ]
        
        conversation_history = []
        
        for agent_name, system_prompt in agents:
            self._emit_progress(f"🤖 {agent_name} is working...")
            
            # Create agent-specific prompt
            if agent_name == "Generator":
                # Special prompt for Generator to ensure file generation
                agent_prompt = f"""
                {system_prompt}
                
                Task: {initial_message}
                
                CRITICAL: You MUST generate actual Task-Magic files in this format:
                ```.ai/plans/PLAN.md
                # Project Overview
                [actual content here]
                ```
                
                ```.ai/tasks/task001_description.md
                ---
                status: pending
                priority: high
                dependencies: []
                ---
                # Task Title
                [actual task description]
                ```
                
                Generate ALL required files with real content based on the project plan!
                """
            else:
                agent_prompt = f"""
                {system_prompt}
                
                Previous conversation:
                {chr(10).join(conversation_history)}
                
                Task: {initial_message}
                
                Please provide your specialized response as {agent_name}.
                """
            
            try:
                response = self.model.generate_content(agent_prompt)
                agent_response = f"{agent_name}: {response.text}"
                conversation_history.append(agent_response)
                
                # Extract files from this agent's response
                self._extract_files_from_text(response.text)
                
            except Exception as e:
                logger.warning(f"Error with {agent_name}: {e}")
                self._emit_progress(f"⚠️ Error with {agent_name}: {str(e)}")
    
    def _extract_files_from_text(self, text: str):
        """Extract file contents from text response"""
        
        # Look for file blocks in the format:
        # ```filename
        # content
        # ```
        file_pattern = r'```([^\n]+)\n(.*?)```'
        matches = re.findall(file_pattern, text, re.DOTALL)
        
        for filename, file_content in matches:
            # Clean up the filename and content
            filename = filename.strip()
            file_content = file_content.strip()
            
            # Skip code language markers
            if filename in ['markdown', 'json', 'yaml', 'txt', 'md', 'python', 'javascript', 'bash']:
                continue
            
            # Check if it's a Task-Magic file path
            if filename.startswith('.ai/') or '/ai/' in filename:
                # Ensure proper file extensions
                if filename and file_content:
                    # Add .md extension if missing
                    if not filename.endswith('.md'):
                        filename += '.md'
                    
                    self.generated_files[filename] = file_content
                    self._emit_progress(f"📄 Extracted file: {filename}")
            elif any(keyword in filename.lower() for keyword in ['plan', 'task', 'feature']):
                # It might be a Task-Magic file without the .ai/ prefix
                if not filename.startswith('.ai/'):
                    # Determine the correct path
                    if 'task' in filename.lower():
                        filename = f".ai/tasks/{filename}"
                    elif 'feature' in filename.lower():
                        filename = f".ai/plans/features/{filename}"
                    elif 'plan' in filename.lower():
                        filename = f".ai/plans/{filename}"
                    else:
                        filename = f".ai/{filename}"
                
                # Add .md extension if missing
                if not filename.endswith('.md'):
                    filename += '.md'
                    
                self.generated_files[filename] = file_content
                self._emit_progress(f"📄 Extracted file: {filename}")
            
    def _format_examples(self, similar_projects: List[Dict]) -> str:
        """Format similar projects as examples for RAG"""
        if not similar_projects:
            return ""
            
        examples = "Here are similar successful projects for reference:\n\n"
        
        for proj in similar_projects[:2]:
            plan_md = proj['generated_files'].get('.ai/plans/PLAN.md', '')
            if plan_md:
                examples += f"EXAMPLE:\n{plan_md[:500]}...\n\n"
                
        return examples
            
    def _emit_progress(self, message: str):
        """Emit progress update if callback is provided"""
        if self.progress_callback:
            self.progress_callback(message)
        logger.info(message)
