"""
Prompt Generation Worker Thread
Handles AI prompt generation in background thread
"""

from PyQt6.QtCore import QObject, QThread, pyqtSignal
from typing import Optional, Dict, Any
import traceback


class PromptWorker(QObject):
    """Worker thread for prompt generation"""
    
    # Signals
    progress_update = pyqtSignal(str)  # Progress messages
    prompt_generated = pyqtSignal(str)  # Final prompt
    error_occurred = pyqtSignal(str)   # Error messages
    finished = pyqtSignal()             # Task completed
    
    def __init__(self, prompt_engineer, project_plan: str, persona_key: Optional[str] = None, format_key: Optional[str] = None):
        super().__init__()
        self.prompt_engineer = prompt_engineer
        self.project_plan = project_plan
        self.persona_key = persona_key
        self.format_key = format_key
        
    def run(self):
        """Generate prompt in background thread"""
        try:
            # Emit progress
            self.progress_update.emit("🔍 Analyzing project requirements...")
            
            # Get persona and format if specified
            persona = None
            format_spec = None
            
            if self.persona_key:
                persona = self.prompt_engineer.persona_library.get(self.persona_key)
                self.progress_update.emit(f"📝 Using {self.persona_key} persona...")
            
            if self.format_key:
                format_spec = self.prompt_engineer.format_templates.get(self.format_key)
                self.progress_update.emit(f"📋 Applying {self.format_key} format...")
            
            # Generate structured prompt
            self.progress_update.emit("🤖 Generating PCTF structured prompt...")
            structured_prompt = self.prompt_engineer.generate_structured_prompt(
                project_description=self.project_plan,
                persona=persona,
                format_spec=format_spec
            )
            
            # Emit the generated prompt
            self.progress_update.emit("✅ Prompt generation complete!")
            self.prompt_generated.emit(structured_prompt)
            
        except Exception as e:
            error_msg = f"Error generating prompt: {str(e)}\n{traceback.format_exc()}"
            self.error_occurred.emit(error_msg)
        finally:
            self.finished.emit()
