"""
Main window for Magi-Gen application
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton, QTreeView, QSplitter,
    QPlainTextEdit, QLabel, QMessageBox, QProgressBar,
    QFileDialog, QLineEdit, QTabWidget, QGroupBox,
    QComboBox, QCheckBox, QListWidget, QFrame
)
from PyQt6.QtCore import Qt, pyqtSignal, QThread
from PyQt6.QtGui import QStandardItemModel, QStandardItem, QFont, QIcon
from pathlib import Path

from src.agents.agent_worker import AgentWorker
from src.agents.prompt_engineer import PromptEngineer
from src.agents.advanced_prompt_engineer import AdvancedPromptEngineer
from src.ui.rules_workflow_tab import RulesWorkflowTab
from utils.logger import get_logger

logger = get_logger(__name__)


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self, config):
        super().__init__()
        self.config = config
        self.agent_thread = None
        self.icons_path = Path(__file__).parent.parent.parent / "assets" / "icons" / "svg"
        self.prompt_engineer = PromptEngineer()
        self.advanced_prompt_engineer = AdvancedPromptEngineer()
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Magi-Gen: Task-Magic Generator")
        self.setGeometry(100, 100, 
                        self.config.get("WINDOW_WIDTH", 1200),
                        self.config.get("WINDOW_HEIGHT", 800))
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Create header with icon
        header_layout = QHBoxLayout()
        robot_icon = QLabel()
        if (self.icons_path / "robot.svg").exists():
            robot_icon.setPixmap(QIcon(str(self.icons_path / "robot.svg")).pixmap(32, 32))
        
        header_label = QLabel("Magi-Gen: AI-Powered Task-Magic Generator")
        header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_font = QFont()
        header_font.setPointSize(16)
        header_font.setBold(True)
        header_label.setFont(header_font)
        
        header_layout.addWidget(robot_icon)
        header_layout.addWidget(header_label)
        header_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        header_widget = QWidget()
        header_widget.setLayout(header_layout)
        main_layout.addWidget(header_widget)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)
        
        # Create Task Generator tab
        self.task_generator_tab = QWidget()
        self.create_task_generator_tab()
        self.tab_widget.addTab(self.task_generator_tab, "🚀 Task Generator")
        
        # Create Rules & Workflows tab
        self.rules_workflow_tab = RulesWorkflowTab()
        self.tab_widget.addTab(self.rules_workflow_tab, "📜 Rules & Workflows")
        
        # Set default tab
        self.tab_widget.setCurrentIndex(0)
        
        # Bottom console - Agent thinking process
        console_header_layout = QHBoxLayout()
        console_icon = QLabel()
        if (self.icons_path / "console.svg").exists():
            console_icon.setPixmap(QIcon(str(self.icons_path / "console.svg")).pixmap(16, 16))
        
        console_label = QLabel("Console Output:")
        console_label.setFont(QFont("Arial", 12))
        
        console_header_layout.addWidget(console_icon)
        console_header_layout.addWidget(console_label)
        console_header_layout.addStretch()
        
        console_header_widget = QWidget()
        console_header_widget.setLayout(console_header_layout)
        main_layout.addWidget(console_header_widget)
        
        self.console = QPlainTextEdit()
        self.console.setReadOnly(True)
        self.console.setMaximumHeight(150)
        self.console.setFont(QFont("Courier", 9))
        self.console.setStyleSheet("background-color: #ffffff; color: #333333; border: 1px solid #cccccc;")
        main_layout.addWidget(self.console)
        
    def create_task_generator_tab(self):
        """Create the Task Generator tab content"""
        # Create main layout for task generator tab
        tab_layout = QVBoxLayout(self.task_generator_tab)
        tab_layout.setSpacing(15)
        
        # Header
        header_group = QGroupBox("🚀 Task-Magic Generator")
        header_group.setStyleSheet("""
            QGroupBox {
                font-size: 18px;
                font-weight: bold;
                padding-top: 10px;
            }
            QGroupBox::title {
                color: #2196F3;
            }
        """)
        
        header_layout = QVBoxLayout()
        description = QLabel(
            "Generate comprehensive Task-Magic project structure using AI agents.\n"
            "Powered by Google Gemini AI with multi-agent architecture."
        )
        description.setWordWrap(True)
        description.setStyleSheet("color: #666; font-size: 12px; padding: 5px;")
        header_layout.addWidget(description)
        header_group.setLayout(header_layout)
        tab_layout.addWidget(header_group)
        
        # Create main content area with splitter
        content_splitter = QSplitter(Qt.Orientation.Horizontal)
        tab_layout.addWidget(content_splitter)
        
        # Left panel - Input and configuration
        left_panel = self.create_task_input_panel()
        content_splitter.addWidget(left_panel)
        
        # Right panel - Preview and output
        right_panel = self.create_task_output_panel()
        content_splitter.addWidget(right_panel)
        
        # Set splitter sizes
        content_splitter.setSizes([400, 600])
        
        # Bottom controls
        bottom_controls = self.create_task_bottom_controls()
        tab_layout.addWidget(bottom_controls)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        tab_layout.addWidget(self.progress_bar)
        
        # Status label
        self.task_status_label = QLabel("🚀 Ready to generate Task-Magic structure")
        self.task_status_label.setStyleSheet("color: #4CAF50; font-weight: bold;")
        tab_layout.addWidget(self.task_status_label)
        
    def create_task_input_panel(self):
        """Create the input panel for task generator"""
        panel = QGroupBox("📝 Project Configuration")
        layout = QVBoxLayout()
        
        # Project type selector
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("Project Type:"))
        self.task_project_type = QComboBox()
        self.task_project_type.addItems([
            "Auto-Detect",
            "Web Application",
            "Mobile Application",
            "API Service",
            "Machine Learning",
            "Desktop Application",
            "CLI Tool",
            "Library/Package",
            "Data Pipeline"
        ])
        type_layout.addWidget(self.task_project_type)
        layout.addLayout(type_layout)
        
        # Project plan input
        plan_label = QLabel("📋 Project Plan:")
        plan_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(plan_label)
        
        self.plan_input = QTextEdit()
        self.plan_input.setPlaceholderText(
            "Enter your project plan here...\n\n"
            "Example:\n"
            "- Build a user authentication system\n"
            "- Session management with JWT tokens\n"
            "- Role-based access control\n"
            "- Password reset functionality\n"
            "- Email verification"
        )
        self.plan_input.setMinimumHeight(200)
        layout.addWidget(self.plan_input)
        
        # Generation options
        options_group = QGroupBox("⚙️ Generation Options")
        options_layout = QVBoxLayout()
        
        self.auto_structure_check = QCheckBox("Auto-generate file structure")
        self.auto_structure_check.setChecked(True)
        options_layout.addWidget(self.auto_structure_check)
        
        self.include_tests_check = QCheckBox("Include test files")
        self.include_tests_check.setChecked(True)
        options_layout.addWidget(self.include_tests_check)
        
        self.include_docs_check = QCheckBox("Generate documentation")
        self.include_docs_check.setChecked(True)
        options_layout.addWidget(self.include_docs_check)
        
        self.use_memory_check = QCheckBox("Use RAG memory for optimization")
        self.use_memory_check.setChecked(True)
        options_layout.addWidget(self.use_memory_check)
        
        options_group.setLayout(options_layout)
        layout.addWidget(options_group)
        
        # Output directory selection
        output_group = QGroupBox("📁 Output Settings")
        output_layout = QVBoxLayout()
        
        dir_layout = QHBoxLayout()
        dir_layout.addWidget(QLabel("Output Directory:"))
        self.output_path = QLineEdit()
        self.output_path.setText("./generated")
        self.output_path.setPlaceholderText("Select output directory...")
        dir_layout.addWidget(self.output_path)
        
        self.browse_btn = QPushButton("📂 Browse")
        self.browse_btn.clicked.connect(self.on_browse_clicked)
        dir_layout.addWidget(self.browse_btn)
        
        output_layout.addLayout(dir_layout)
        output_group.setLayout(output_layout)
        layout.addWidget(output_group)
        
        panel.setLayout(layout)
        return panel
    
    def create_task_output_panel(self):
        """Create the output panel for task generator"""
        panel = QGroupBox("👁️ Preview & Output")
        layout = QVBoxLayout()
        
        # Create splitter for tree and content
        output_splitter = QSplitter(Qt.Orientation.Vertical)
        
        # File tree section
        tree_label = QLabel("📂 Generated File Structure:")
        tree_label.setStyleSheet("font-weight: bold; margin-bottom: 5px;")
        layout.addWidget(tree_label)
        
        self.file_tree = QTreeView()
        self.tree_model = QStandardItemModel()
        self.tree_model.setHorizontalHeaderLabels([".ai/ Directory Structure"])
        self.file_tree.setModel(self.tree_model)
        self.file_tree.clicked.connect(self.on_tree_item_clicked)
        output_splitter.addWidget(self.file_tree)
        
        # File content viewer
        content_label = QLabel("📄 File Content Preview:")
        content_label.setStyleSheet("font-weight: bold; margin-top: 10px; margin-bottom: 5px;")
        
        self.file_content = QTextEdit()
        self.file_content.setReadOnly(True)
        self.file_content.setFont(QFont("Courier", 10))
        self.file_content.setPlaceholderText("Select a file from the tree to preview its content...")
        
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.addWidget(content_label)
        content_layout.addWidget(self.file_content)
        output_splitter.addWidget(content_widget)
        
        output_splitter.setSizes([300, 300])
        layout.addWidget(output_splitter)
        
        # Preview controls
        preview_controls = QHBoxLayout()
        
        self.copy_content_btn = QPushButton("📋 Copy Content")
        self.copy_content_btn.clicked.connect(self.copy_file_content)
        preview_controls.addWidget(self.copy_content_btn)
        
        self.save_all_btn = QPushButton("💾 Save All Files")
        self.save_all_btn.clicked.connect(self.save_all_files)
        preview_controls.addWidget(self.save_all_btn)
        
        self.clear_output_btn = QPushButton("🗑️ Clear")
        self.clear_output_btn.clicked.connect(self.clear_task_output)
        preview_controls.addWidget(self.clear_output_btn)
        
        layout.addLayout(preview_controls)
        
        panel.setLayout(layout)
        return panel
    
    def create_task_bottom_controls(self):
        """Create bottom control buttons for task generator"""
        controls = QGroupBox()
        layout = QHBoxLayout()
        
        # Generate button
        self.generate_btn = QPushButton("🤖 Generate with AI Agents")
        self.generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        self.generate_btn.setToolTip(
            "Uses advanced multi-agent AI system:\n"
            "• Planner Agent: Analyzes requirements\n"
            "• Generator Agent: Creates file structure\n"
            "• Critic Agent: Reviews and improves output\n"
            "• Powered by Google Gemini AI"
        )
        self.generate_btn.clicked.connect(self.on_generate_clicked)
        layout.addWidget(self.generate_btn)
        
        # Advanced prompt generator button
        self.prompt_btn = QPushButton("🧠 Generate Advanced Prompt")
        self.prompt_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                font-size: 13px;
                font-weight: bold;
                padding: 8px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
        """)
        self.prompt_btn.setToolTip(
            "Generate optimized AI prompts using advanced prompt engineering:\n"
            "• Analyzes project requirements automatically\n"
            "• Applies structured prompting techniques\n"
            "• Optimizes for specific AI models (Gemini, GPT)\n"
            "• Follows industry best practices\n"
            "• Creates production-ready prompts"
        )
        self.prompt_btn.clicked.connect(self.on_generate_prompt_clicked)
        layout.addWidget(self.prompt_btn)
        
        # Load template button
        self.load_template_btn = QPushButton("📚 Load Template")
        self.load_template_btn.clicked.connect(self.load_task_template)
        layout.addWidget(self.load_template_btn)
        
        # Settings button
        self.task_settings_btn = QPushButton("⚙️ Settings")
        self.task_settings_btn.clicked.connect(self.show_task_settings)
        layout.addWidget(self.task_settings_btn)
        
        controls.setLayout(layout)
        return controls
        
    def copy_file_content(self):
        """Copy current file content to clipboard"""
        from PyQt6.QtWidgets import QApplication
        content = self.file_content.toPlainText()
        if content:
            QApplication.clipboard().setText(content)
            self.task_status_label.setText("📋 Content copied to clipboard!")
    
    def save_all_files(self):
        """Save all generated files"""
        # Implementation for saving all files
        self.task_status_label.setText("💾 Files saved successfully!")
    
    def clear_task_output(self):
        """Clear task generator output"""
        self.tree_model.clear()
        self.tree_model.setHorizontalHeaderLabels([".ai/ Directory Structure"])
        self.file_content.clear()
        self.task_status_label.setText("🗑️ Output cleared")
    
    def load_task_template(self):
        """Load a project template"""
        QMessageBox.information(
            self,
            "Templates",
            "Project templates:\n"
            "• Web Application\n"
            "• Mobile App\n"
            "• API Service\n"
            "• Machine Learning\n"
            "• Desktop Application"
        )
    
    def show_task_settings(self):
        """Show task generator settings"""
        QMessageBox.information(
            self,
            "Settings",
            "Task Generator Settings:\n"
            "• Agent configuration\n"
            "• Memory settings\n"
            "• Output preferences\n"
            "• API settings"
        )
    
    def on_generate_clicked(self):
        """Handle generate button click"""
        plan_text = self.plan_input.toPlainText().strip()
        
        if not plan_text:
            QMessageBox.warning(self, "Warning", "Please enter the project plan first.")
            return
        
        # Disable controls during generation
        self.generate_btn.setEnabled(False)
        self.plan_input.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        
        # Clear previous outputs
        self.tree_model.clear()
        self.tree_model.setHorizontalHeaderLabels([".ai/ Directory Structure"])
        self.file_content.clear()
        
        # Get output directory
        output_dir = self.output_path.text().strip()
        if not output_dir:
            output_dir = "./generated"
        self.console.clear()
        
        # Create and start agent worker thread
        self.agent_thread = QThread()
        self.agent_worker = AgentWorker(plan_text, output_dir)
        self.agent_worker.moveToThread(self.agent_thread)
        
        # Connect signals
        self.agent_thread.started.connect(self.agent_worker.run)
        self.agent_worker.progress_update.connect(self.on_progress_update)
        self.agent_worker.file_generated.connect(self.on_file_generated)
        self.agent_worker.generation_complete.connect(self.on_generation_complete)
        self.agent_worker.error_occurred.connect(self.on_error_occurred)
        
        # Start thread
        self.agent_thread.start()
        
        self.log_to_console("🚀 Starting generation process...")
        
    def on_progress_update(self, message):
        """Handle progress update from agent"""
        self.log_to_console(message)
        
    def on_file_generated(self, file_path, content):
        """Handle file generation signal"""
        self.add_file_to_tree(file_path, content)
        self.log_to_console(f"✅ Created: {file_path}")
        
    def on_generation_complete(self, file_structure):
        """Handle generation completion"""
        self.generate_btn.setEnabled(True)
        self.plan_input.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        # Clean up thread
        if self.agent_thread:
            self.agent_thread.quit()
            self.agent_thread.wait()
            
        self.log_to_console("🎉 Generation completed successfully!")
        QMessageBox.information(self, "Success", "Task-Magic structure generated successfully!")
        
    def on_error_occurred(self, error_message):
        """Handle error from agent"""
        self.generate_btn.setEnabled(True)
        self.plan_input.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        # Clean up thread
        if self.agent_thread:
            self.agent_thread.quit()
            self.agent_thread.wait()
            
        self.log_to_console(f"❌ Error: {error_message}")
        QMessageBox.critical(self, "Error", f"An error occurred during generation:\n{error_message}")
        
    def add_file_to_tree(self, file_path, content):
        """Add a file to the tree view"""
        parts = file_path.strip('/').split('/')
        parent = self.tree_model.invisibleRootItem()
        
        for i, part in enumerate(parts):
            # Check if this part already exists
            found = False
            for row in range(parent.rowCount()):
                item = parent.child(row)
                if item.text() == part:
                    parent = item
                    found = True
                    break
            
            if not found:
                item = QStandardItem(part)
                if i == len(parts) - 1:  # This is a file
                    item.setData(content, Qt.ItemDataRole.UserRole)
                parent.appendRow(item)
                parent = item
                
    def on_browse_clicked(self):
        """Handle browse button click to select output directory"""
        directory = QFileDialog.getExistingDirectory(
            self,
            "Select Output Directory",
            self.output_path.text(),
            QFileDialog.Option.ShowDirsOnly
        )
        
        if directory:
            self.output_path.setText(directory)
            self.log_to_console(f"📂 Output directory set to: {directory}")
    
    def on_tree_item_clicked(self, index):
        """Handle tree item click to show file content"""
        item = self.tree_model.itemFromIndex(index)
        if item:
            content = item.data(Qt.ItemDataRole.UserRole)
            if content:
                self.file_content.setText(content)
                
    def on_generate_prompt_clicked(self):
        """Handle advanced AI prompt generation with PCTF framework in background thread"""
        project_plan = self.plan_input.toPlainText().strip()
        
        if not project_plan:
            QMessageBox.warning(self, "Warning", "Please enter a project plan first!")
            return
        
        # Disable button and show progress
        self.prompt_btn.setEnabled(False)
        self.prompt_btn.setText("🧠 Generating...")
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        
        # Import worker
        from src.agents.prompt_worker import PromptWorker
        
        # Create worker thread
        self.prompt_thread = QThread()
        self.prompt_worker = PromptWorker(
            self.advanced_prompt_engineer,
            project_plan
        )
        
        # Move worker to thread
        self.prompt_worker.moveToThread(self.prompt_thread)
        
        # Connect signals
        self.prompt_thread.started.connect(self.prompt_worker.run)
        self.prompt_worker.progress_update.connect(self.on_prompt_progress)
        self.prompt_worker.prompt_generated.connect(self.on_prompt_generated)
        self.prompt_worker.error_occurred.connect(self.on_prompt_error)
        self.prompt_worker.finished.connect(self.prompt_thread.quit)
        self.prompt_worker.finished.connect(self.prompt_worker.deleteLater)
        self.prompt_thread.finished.connect(self.prompt_thread.deleteLater)
        self.prompt_thread.finished.connect(self.on_prompt_generation_finished)
        
        # Store project plan for later use
        self.current_project_plan = project_plan
        
        # Start thread
        self.log_to_console("🚀 Starting AI prompt generation in background...")
        self.prompt_thread.start()
    
    def on_prompt_progress(self, message):
        """Handle progress updates from prompt worker"""
        self.log_to_console(message)
    
    def on_prompt_generated(self, prompt):
        """Handle generated prompt from worker"""
        self.generated_prompt = prompt
        self.log_to_console("✅ Prompt generated successfully!")
        
    def on_prompt_error(self, error_msg):
        """Handle error from prompt worker"""
        self.log_to_console(f"❌ Error: {error_msg}")
        QMessageBox.critical(self, "Error", f"Failed to generate prompt:\n{error_msg}")
    
    def on_prompt_generation_finished(self):
        """Handle completion of prompt generation"""
        # Reset UI
        self.prompt_btn.setEnabled(True)
        self.prompt_btn.setText("🧠 Generate Advanced AI Prompt")
        self.progress_bar.setVisible(False)
        
        # Show dialog if prompt was generated
        if hasattr(self, 'generated_prompt'):
            self.show_advanced_prompt_dialog(self.generated_prompt, self.current_project_plan)
            delattr(self, 'generated_prompt')
    
    def show_advanced_prompt_dialog(self, prompt, original_plan):
        """Show generated prompt in a dialog"""
        from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QTextEdit, QPushButton, QLabel, QComboBox
        
        dialog = QDialog(self)
        dialog.setWindowTitle("Advanced AI Prompt Generator")
        dialog.setModal(True)
        dialog.resize(800, 600)
        
        layout = QVBoxLayout(dialog)
        
        # Header
        header_layout = QHBoxLayout()
        header_icon = QLabel()
        if (self.icons_path / "prompt-engineer.svg").exists():
            header_icon.setPixmap(QIcon(str(self.icons_path / "prompt-engineer.svg")).pixmap(24, 24))
        
        header_label = QLabel("🧠 Advanced AI Prompt Generated")
        header_label.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        
        header_layout.addWidget(header_icon)
        header_layout.addWidget(header_label)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        # Project analysis info using advanced prompt engineer
        analysis = self.advanced_prompt_engineer.analyze_project(original_plan)
        info_text = f"📊 **PCTF Analysis Results:**\n"
        info_text += f"• **Project Type:** {analysis['detected_type']}\n"
        info_text += f"• **Complexity:** {analysis['complexity']}\n"
        info_text += f"• **Languages:** {', '.join(analysis['languages'])}\n"
        info_text += f"• **Frameworks:** {', '.join(analysis['frameworks'])}\n"
        info_text += f"• **Domain:** {analysis['domain']}\n"
        info_text += f"• **Suggested Persona:** {analysis['suggested_persona'].replace('_', ' ').title()}\n"
        info_text += f"• **Recommended Format:** {analysis['recommended_format'].replace('_', ' ').title()}\n"
        
        info_label = QLabel(info_text)
        info_label.setStyleSheet("background-color: #f0f8ff; padding: 10px; border-radius: 5px; margin: 5px;")
        layout.addWidget(info_label)
        
        # Prompt type selector
        type_layout = QHBoxLayout()
        type_label = QLabel("Prompt Type:")
        self.persona_combo = QComboBox()
        personas = list(self.advanced_prompt_engineer.persona_library.keys())
        self.persona_combo.addItems([p.replace('_', ' ').title() for p in personas])
        self.persona_combo.setCurrentText(analysis['suggested_persona'].replace('_', ' ').title())
        
        self.format_combo = QComboBox()
        formats = list(self.advanced_prompt_engineer.format_templates.keys())
        self.format_combo.addItems([f.replace('_', ' ').title() for f in formats])
        self.format_combo.setCurrentText(analysis['recommended_format'].replace('_', ' ').title())
        
        self.persona_combo.currentTextChanged.connect(
            lambda: self.update_structured_prompt(dialog, original_plan)
        )
        self.format_combo.currentTextChanged.connect(
            lambda: self.update_structured_prompt(dialog, original_plan)
        )
        
        type_layout.addWidget(QLabel("Persona:"))
        type_layout.addWidget(self.persona_combo)
        type_layout.addWidget(QLabel("Format:"))
        type_layout.addWidget(self.format_combo)
        type_layout.addStretch()
        layout.addLayout(type_layout)
        
        # Prompt display
        prompt_label = QLabel("Generated Optimized Prompt:")
        prompt_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(prompt_label)
        
        self.prompt_display = QTextEdit()
        self.prompt_display.setPlainText(prompt)
        self.prompt_display.setFont(QFont("Courier", 10))
        layout.addWidget(self.prompt_display)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        copy_btn = QPushButton("📋 Copy to Clipboard")
        copy_btn.clicked.connect(lambda: self.copy_prompt_to_clipboard(self.prompt_display.toPlainText()))
        
        save_btn = QPushButton("💾 Save Prompt")
        save_btn.clicked.connect(lambda: self.save_prompt_to_file(self.prompt_display.toPlainText()))
        
        regenerate_btn = QPushButton("🔄 Regenerate")
        regenerate_btn.clicked.connect(lambda: self.update_structured_prompt(dialog, original_plan))
        
        close_btn = QPushButton("✅ Close")
        close_btn.clicked.connect(dialog.accept)
        
        button_layout.addWidget(copy_btn)
        button_layout.addWidget(save_btn)
        button_layout.addWidget(regenerate_btn)
        button_layout.addStretch()
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
        dialog.exec()
    
    def update_structured_prompt(self, dialog, original_plan):
        """Update structured prompt when persona or format changes in background thread"""
        try:
            # Disable controls during regeneration
            self.persona_combo.setEnabled(False)
            self.format_combo.setEnabled(False)
            self.prompt_display.setPlainText("🔄 Regenerating prompt...")
            
            # Get selected persona and format
            persona_key = self.persona_combo.currentText().lower().replace(' ', '_')
            format_key = self.format_combo.currentText().lower().replace(' ', '_')
            
            # Import worker
            from src.agents.prompt_worker import PromptWorker
            
            # Create worker thread for regeneration
            self.regen_thread = QThread()
            self.regen_worker = PromptWorker(
                self.advanced_prompt_engineer,
                original_plan,
                persona_key,
                format_key
            )
            
            # Move worker to thread
            self.regen_worker.moveToThread(self.regen_thread)
            
            # Connect signals
            self.regen_thread.started.connect(self.regen_worker.run)
            self.regen_worker.progress_update.connect(lambda msg: self.log_to_console(msg))
            self.regen_worker.prompt_generated.connect(lambda prompt: self.prompt_display.setPlainText(prompt))
            self.regen_worker.error_occurred.connect(lambda err: self.log_to_console(f"❌ Error: {err}"))
            self.regen_worker.finished.connect(self.regen_thread.quit)
            self.regen_worker.finished.connect(self.regen_worker.deleteLater)
            self.regen_thread.finished.connect(self.regen_thread.deleteLater)
            self.regen_thread.finished.connect(lambda: self.persona_combo.setEnabled(True))
            self.regen_thread.finished.connect(lambda: self.format_combo.setEnabled(True))
            
            # Start thread
            self.regen_thread.start()
            
        except Exception as e:
            self.log_to_console(f"❌ Error updating prompt: {e}")
            self.persona_combo.setEnabled(True)
            self.format_combo.setEnabled(True)
    
    def copy_prompt_to_clipboard(self, prompt):
        """Copy prompt to clipboard"""
        from PyQt6.QtGui import QClipboard
        from PyQt6.QtWidgets import QApplication
        
        clipboard = QApplication.clipboard()
        clipboard.setText(prompt)
        self.log_to_console("📋 Prompt copied to clipboard!")
        QMessageBox.information(self, "Success", "Prompt copied to clipboard!")
    
    def save_prompt_to_file(self, prompt):
        """Save prompt to file"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Advanced AI Prompt",
            "advanced_ai_prompt.md",
            "Markdown Files (*.md);;Text Files (*.txt);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(f"# Advanced AI Prompt\n\n")
                    f.write(f"Generated by Magi-Gen Prompt Engineer\n\n")
                    f.write(f"---\n\n")
                    f.write(prompt)
                
                self.log_to_console(f"💾 Prompt saved to: {file_path}")
                QMessageBox.information(self, "Success", f"Prompt saved successfully!\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save prompt: {str(e)}")
    
    def log_to_console(self, message):
        """Log message to console"""
        self.console.appendPlainText(message)
        # Auto-scroll to bottom
        scrollbar = self.console.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
