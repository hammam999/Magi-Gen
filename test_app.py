"""
Test script for Magi-Gen application with new tabs
"""

import sys
import os
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from PyQt6.QtWidgets import QApplication
from src.ui.main_window import MainWindow

def test_application():
    """Test the application with all tabs"""
    app = QApplication(sys.argv)
    
    # Apply modern style
    app.setStyleSheet("""
        QMainWindow {
            background-color: #f5f5f5;
        }
        QTabWidget::pane {
            border: 1px solid #cccccc;
            background-color: white;
        }
        QTabBar::tab {
            background-color: #e0e0e0;
            padding: 8px 16px;
            margin-right: 2px;
            font-weight: bold;
        }
        QTabBar::tab:selected {
            background-color: white;
            color: #2196F3;
        }
        QGroupBox {
            border: 1px solid #d0d0d0;
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
        }
        QTextEdit, QLineEdit, QListWidget, QTreeView {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            padding: 5px;
            background-color: white;
        }
        QTextEdit:focus, QLineEdit:focus {
            border: 2px solid #2196F3;
        }
        QPushButton {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            padding: 6px 12px;
            background-color: #f8f8f8;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #e8e8e8;
        }
        QPushButton:pressed {
            background-color: #d8d8d8;
        }
        QComboBox {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            padding: 5px;
            background-color: white;
        }
        QCheckBox {
            spacing: 5px;
            padding: 3px;
        }
        QCheckBox::indicator {
            width: 16px;
            height: 16px;
        }
        QProgressBar {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            text-align: center;
        }
        QProgressBar::chunk {
            background-color: #4CAF50;
            border-radius: 3px;
        }
        QPlainTextEdit {
            border: 1px solid #d0d0d0;
            border-radius: 4px;
            background-color: #f8f8f8;
            font-family: 'Courier New', monospace;
        }
    """)
    
    # Create test configuration
    config = {
        "WINDOW_WIDTH": 1400,
        "WINDOW_HEIGHT": 900,
        "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY", "test-key")
    }
    
    # Create and show main window
    window = MainWindow(config)
    
    # Set test data for demonstration
    window.plan_input.setPlainText(
        "Test Project Plan:\n"
        "- Create a web application for task management\n"
        "- User authentication with JWT\n"
        "- RESTful API backend\n"
        "- React frontend with Material-UI\n"
        "- PostgreSQL database"
    )
    
    # Log some test messages to console
    window.console.appendPlainText("🚀 Magi-Gen Application Started")
    window.console.appendPlainText("📦 Version: 2.0.0")
    window.console.appendPlainText("🔧 Multi-Agent System: Ready")
    window.console.appendPlainText("🧠 AI Model: Gemini Flash 2.0")
    window.console.appendPlainText("💾 Memory System: FAISS Vector Store")
    window.console.appendPlainText("✅ All systems operational")
    
    # Show the window
    window.show()
    
    # Print tab information
    print("\n" + "="*50)
    print("🎉 Magi-Gen Application Test")
    print("="*50)
    print("\nAvailable Tabs:")
    print("1. 🚀 Task Generator - Generate Task-Magic project structures")
    print("2. 📜 Rules & Workflows - Create project-specific rules and workflows")
    print("\nFeatures:")
    print("✅ Professional UI design with consistent styling")
    print("✅ Multi-agent AI system integration")
    print("✅ Advanced prompt engineering")
    print("✅ Rules and workflow generation")
    print("✅ Template library")
    print("✅ RAG memory system")
    print("\n" + "="*50)
    
    sys.exit(app.exec())

if __name__ == "__main__":
    test_application()
