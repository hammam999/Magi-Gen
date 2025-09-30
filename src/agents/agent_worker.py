"""
Agent Worker for handling AI generation in a separate thread
"""

from PyQt6.QtCore import QObject, pyqtSignal
import traceback
from typing import Dict, List

from agents.multi_agent_system import MultiAgentSystem
from generator.file_generator import FileGenerator
from utils.logger import get_logger

logger = get_logger(__name__)


class AgentWorker(QObject):
    """Worker class for running AI agents in a separate thread"""
    
    # Signals for communication with UI
    progress_update = pyqtSignal(str)
    file_generated = pyqtSignal(str, str)  # file_path, content
    generation_complete = pyqtSignal(dict)  # file_structure
    error_occurred = pyqtSignal(str)
    
    def __init__(self, plan_text: str, output_dir: str = "./generated"):
        super().__init__()
        self.plan_text = plan_text
        self.output_dir = output_dir
        self.file_structure = {}
        
    def run(self):
        """Main execution method for the worker"""
        try:
            logger.info("Starting agent worker")
            self.progress_update.emit("🤖 Initializing agent system...")
            
            # Initialize multi-agent system
            self.agent_system = MultiAgentSystem(
                progress_callback=self._on_agent_progress
            )
            
            self.progress_update.emit("📋 Analyzing project plan...")
            
            # Process the plan with the multi-agent system
            files = self.agent_system.process_plan(self.plan_text)
            
            # Debug: Log what was generated
            self.progress_update.emit(f"📊 Generated files count: {len(files)}")
            for filename in files.keys():
                self.progress_update.emit(f"  - {filename}")
            
            if not files:
                # Try to provide more helpful error message
                self.progress_update.emit("⚠️ No files were generated. Checking for issues...")
                self.progress_update.emit("💡 Tip: Make sure the project plan is clear and detailed")
                raise Exception("No files were generated. The AI may need a more detailed project plan.")
            
            self.progress_update.emit("📁 Creating file structure...")
            
            # Generate files and emit signals
            file_generator = FileGenerator()
            for file_path, content in files.items():
                self.file_generated.emit(file_path, content)
                self.file_structure[file_path] = content
                
            # Save files to disk using specified output directory
            output_dir = file_generator.save_files(files, self.output_dir)
            self.progress_update.emit(f"💾 Files saved to: {output_dir}")
            
            # Complete the generation
            self.generation_complete.emit(self.file_structure)
            logger.info("Agent worker completed successfully")
            
        except Exception as e:
            error_msg = f"Error generating files: {str(e)}"
            logger.error(f"{error_msg}\n{traceback.format_exc()}")
            self.error_occurred.emit(error_msg)
            
    def _on_agent_progress(self, message: str):
        """Callback for agent progress updates"""
        self.progress_update.emit(message)
