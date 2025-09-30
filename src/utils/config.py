"""
Configuration management for Magi-Gen
"""

import os
from pathlib import Path
from typing import Any, Dict

class Config:
    """Application configuration manager"""
    
    def __init__(self):
        self.config_dict = self._load_config()
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from environment and defaults"""
        return {
            # API Configuration
            "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY", ""),
            
            # Application Settings
            "DEBUG_MODE": os.getenv("DEBUG_MODE", "False").lower() == "true",
            "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO"),
            
            # UI Configuration
            "WINDOW_WIDTH": int(os.getenv("WINDOW_WIDTH", "1200")),
            "WINDOW_HEIGHT": int(os.getenv("WINDOW_HEIGHT", "800")),
            
            # Memory System
            "VECTOR_DB_PATH": Path(os.getenv("VECTOR_DB_PATH", "./data/vector_db")),
            "MAX_MEMORY_ITEMS": int(os.getenv("MAX_MEMORY_ITEMS", "1000")),
            
            # AutoGen Configuration
            "MAX_ITERATIONS": int(os.getenv("MAX_ITERATIONS", "10")),
            "TEMPERATURE": float(os.getenv("TEMPERATURE", "0.7")),
            
            # File Generation
            "OUTPUT_DIR": Path(os.getenv("OUTPUT_DIR", "./generated")),
        }
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value"""
        return self.config_dict.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set configuration value"""
        self.config_dict[key] = value
        
    def update(self, config_dict: Dict[str, Any]):
        """Update multiple configuration values"""
        self.config_dict.update(config_dict)
