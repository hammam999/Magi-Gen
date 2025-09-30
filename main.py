#!/usr/bin/env python3
"""
Magi-Gen: AI-Powered Task-Magic File Generator
Main entry point for the application
"""

import sys
import os
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from ui.main_window import MainWindow
from utils.config import Config
from utils.logger import setup_logger

def main():
    """Main entry point for Magi-Gen application"""
    
    # Load environment variables
    load_dotenv()
    
    # Setup logging
    logger = setup_logger()
    logger.info("Starting Magi-Gen Application")
    
    # Initialize configuration
    config = Config()
    
    # Check for API key
    if not os.getenv("GEMINI_API_KEY"):
        logger.error("GEMINI_API_KEY not found in environment variables")
    
    # Create Qt Application
    app = QApplication(sys.argv)
    app.setApplicationName("Magi-Gen")
    app.setApplicationDisplayName("Magi-Gen: Task-Magic Generator")
    
    # Set application style
    app.setStyle("Fusion")
    
    # Load and apply stylesheet
    style_path = Path(__file__).parent / "assets" / "themes" / "light.qss"
    if style_path.exists():
        with open(style_path, 'r', encoding='utf-8') as f:
            app.setStyleSheet(f.read())
    
    # Create and show main window
    window = MainWindow(config)
    window.show()
    
    # Run application
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
