"""
Rules and Workflow Generator Tab UI
Professional interface for generating project-specific rules and workflows
"""

import os
from pathlib import Path
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTextEdit, QComboBox, QGroupBox, QSplitter, QTabWidget,
    QFileDialog, QMessageBox, QProgressBar, QListWidget,
    QListWidgetItem, QCheckBox, QSpinBox, QGridLayout
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QIcon, QTextCursor

from src.agents.rules_workflow_generator import RulesWorkflowGenerator


class GeneratorThread(QThread):
    """Thread for running generation tasks"""
    progress = pyqtSignal(str)
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)
    
    def __init__(self, generator, project_plan, project_type, generation_type):
        super().__init__()
        self.generator = generator
        self.project_plan = project_plan
        self.project_type = project_type
        self.generation_type = generation_type
    
    def run(self):
        """Run the generation task"""
        try:
            self.progress.emit(f"🔄 Generating {self.generation_type}...")
            
            if self.generation_type == "rules":
                result = self.generator.generate_rules(self.project_plan, self.project_type)
                self.progress.emit("✅ Rules generated successfully!")
            elif self.generation_type == "workflows":
                result = self.generator.generate_workflows(self.project_plan, self.project_type)
                self.progress.emit("✅ Workflows generated successfully!")
            else:  # both
                rules = self.generator.generate_rules(self.project_plan, self.project_type)
                workflows = self.generator.generate_workflows(self.project_plan, self.project_type)
                result = {"rules": rules, "workflows": workflows}
                self.progress.emit("✅ Rules and Workflows generated successfully!")
            
            self.finished.emit(result)
            
        except Exception as e:
            self.error.emit(str(e))


class RulesWorkflowTab(QWidget):
    """Tab for generating rules and workflows"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.generator = None
        self.generated_rules = {}
        self.generated_workflows = {}
        self.init_ui()
        self.init_generator()
    
    def init_ui(self):
        """Initialize the user interface"""
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Header
        header = self.create_header()
        layout.addWidget(header)
        
        # Main content area with splitter
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left panel - Input and configuration
        left_panel = self.create_left_panel()
        splitter.addWidget(left_panel)
        
        # Right panel - Preview and output
        right_panel = self.create_right_panel()
        splitter.addWidget(right_panel)
        
        # Set initial splitter sizes
        splitter.setSizes([400, 600])
        layout.addWidget(splitter)
        
        # Bottom controls
        bottom_controls = self.create_bottom_controls()
        layout.addWidget(bottom_controls)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.hide()
        layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("🚀 Ready to generate rules and workflows")
        self.status_label.setStyleSheet("color: #4CAF50; font-weight: bold;")
        layout.addWidget(self.status_label)
        
        self.setLayout(layout)
    
    def create_header(self):
        """Create header section"""
        header = QGroupBox("🎯 Rules & Workflow Generator")
        header.setStyleSheet("""
            QGroupBox {
                font-size: 18px;
                font-weight: bold;
                padding-top: 10px;
            }
            QGroupBox::title {
                color: #2196F3;
            }
        """)
        
        layout = QVBoxLayout()
        
        description = QLabel(
            "Generate professional project-specific rules and workflows using AI.\n"
            "Input your project plan and let the system create comprehensive guidelines."
        )
        description.setWordWrap(True)
        description.setStyleSheet("color: #666; font-size: 12px; padding: 5px;")
        layout.addWidget(description)
        
        header.setLayout(layout)
        return header
    
    def create_left_panel(self):
        """Create left input panel"""
        panel = QGroupBox("📝 Project Configuration")
        layout = QVBoxLayout()
        
        # Project type selector
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("Project Type:"))
        self.project_type_combo = QComboBox()
        self.project_type_combo.addItems([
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
        self.project_type_combo.currentTextChanged.connect(self.on_project_type_changed)
        type_layout.addWidget(self.project_type_combo)
        layout.addLayout(type_layout)
        
        # Project plan input
        plan_label = QLabel("📋 Project Plan:")
        plan_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(plan_label)
        
        self.project_plan_input = QTextEdit()
        self.project_plan_input.setPlaceholderText(
            "Enter your project plan here...\n\n"
            "Example:\n"
            "- Create a web application for task management\n"
            "- User authentication with JWT\n"
            "- RESTful API with Node.js\n"
            "- React frontend with Material-UI\n"
            "- PostgreSQL database\n"
            "- Real-time updates using WebSocket"
        )
        self.project_plan_input.setMinimumHeight(200)
        layout.addWidget(self.project_plan_input)
        
        # Generation options
        options_group = QGroupBox("⚙️ Generation Options")
        options_layout = QVBoxLayout()
        
        self.generate_rules_check = QCheckBox("Generate Rules Files")
        self.generate_rules_check.setChecked(True)
        options_layout.addWidget(self.generate_rules_check)
        
        self.generate_workflows_check = QCheckBox("Generate Workflows")
        self.generate_workflows_check.setChecked(True)
        options_layout.addWidget(self.generate_workflows_check)
        
        self.use_templates_check = QCheckBox("Use Professional Templates")
        self.use_templates_check.setChecked(True)
        options_layout.addWidget(self.use_templates_check)
        
        self.auto_save_check = QCheckBox("Auto-save to Project")
        self.auto_save_check.setChecked(False)
        options_layout.addWidget(self.auto_save_check)
        
        options_group.setLayout(options_layout)
        layout.addWidget(options_group)
        
        # Template selector
        template_label = QLabel("📚 Template Library:")
        template_label.setStyleSheet("font-weight: bold; margin-top: 10px;")
        layout.addWidget(template_label)
        
        self.template_list = QListWidget()
        self.template_list.setMaximumHeight(100)
        templates = [
            "🌐 Full-Stack Web App",
            "📱 Mobile App with Backend",
            "🔌 Microservices Architecture",
            "🤖 AI/ML Pipeline",
            "🖥️ Desktop Application",
            "⚡ Serverless Functions",
            "📊 Data Analytics Platform",
            "🔧 Developer Tools"
        ]
        self.template_list.addItems(templates)
        self.template_list.itemClicked.connect(self.load_template)
        layout.addWidget(self.template_list)
        
        panel.setLayout(layout)
        return panel
    
    def create_right_panel(self):
        """Create right preview panel"""
        panel = QGroupBox("👁️ Preview & Output")
        layout = QVBoxLayout()
        
        # Tab widget for different outputs
        self.output_tabs = QTabWidget()
        
        # Rules preview tab
        self.rules_preview = QTextEdit()
        self.rules_preview.setReadOnly(True)
        self.rules_preview.setPlaceholderText("Generated rules will appear here...")
        self.output_tabs.addTab(self.rules_preview, "📜 Rules")
        
        # Workflows preview tab
        self.workflows_preview = QTextEdit()
        self.workflows_preview.setReadOnly(True)
        self.workflows_preview.setPlaceholderText("Generated workflows will appear here...")
        self.output_tabs.addTab(self.workflows_preview, "🔄 Workflows")
        
        # Files tab
        self.files_list = QListWidget()
        self.output_tabs.addTab(self.files_list, "📁 Generated Files")
        
        layout.addWidget(self.output_tabs)
        
        # Preview controls
        preview_controls = QHBoxLayout()
        
        self.copy_button = QPushButton("📋 Copy to Clipboard")
        self.copy_button.clicked.connect(self.copy_to_clipboard)
        preview_controls.addWidget(self.copy_button)
        
        self.export_button = QPushButton("💾 Export Files")
        self.export_button.clicked.connect(self.export_files)
        preview_controls.addWidget(self.export_button)
        
        self.clear_button = QPushButton("🗑️ Clear")
        self.clear_button.clicked.connect(self.clear_output)
        preview_controls.addWidget(self.clear_button)
        
        layout.addLayout(preview_controls)
        
        panel.setLayout(layout)
        return panel
    
    def create_bottom_controls(self):
        """Create bottom control buttons"""
        controls = QGroupBox()
        layout = QHBoxLayout()
        
        # Generate button
        self.generate_button = QPushButton("🚀 Generate")
        self.generate_button.setStyleSheet("""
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
        self.generate_button.clicked.connect(self.generate_content)
        layout.addWidget(self.generate_button)
        
        # Load project button
        self.load_project_button = QPushButton("📂 Load Project")
        self.load_project_button.clicked.connect(self.load_project)
        layout.addWidget(self.load_project_button)
        
        # Save to project button
        self.save_to_project_button = QPushButton("💾 Save to Project")
        self.save_to_project_button.clicked.connect(self.save_to_project)
        layout.addWidget(self.save_to_project_button)
        
        # Settings button
        self.settings_button = QPushButton("⚙️ Settings")
        self.settings_button.clicked.connect(self.show_settings)
        layout.addWidget(self.settings_button)
        
        controls.setLayout(layout)
        return controls
    
    def init_generator(self):
        """Initialize the generator"""
        try:
            self.generator = RulesWorkflowGenerator()
            self.status_label.setText("✅ Generator initialized successfully")
        except Exception as e:
            self.status_label.setText(f"❌ Error initializing generator: {str(e)}")
            self.status_label.setStyleSheet("color: red; font-weight: bold;")
    
    def on_project_type_changed(self, text):
        """Handle project type change"""
        # Update placeholder text based on project type
        type_map = {
            "Web Application": "web_app",
            "Mobile Application": "mobile_app",
            "API Service": "api_service",
            "Machine Learning": "ml_project",
            "Desktop Application": "desktop_app",
            "CLI Tool": "cli_tool",
            "Library/Package": "library",
            "Data Pipeline": "data_pipeline"
        }
        
        if text in type_map and self.generator:
            template = self.generator.templates.get(type_map[text], "")
            if template:
                self.rules_preview.setPlainText(f"Template Preview:\n\n{template}")
    
    def load_template(self, item):
        """Load a template into the project plan"""
        template_map = {
            "🌐 Full-Stack Web App": """Project: Full-Stack Web Application
- Frontend: React with TypeScript
- State Management: Redux Toolkit
- UI Library: Material-UI
- Backend: Node.js with Express
- Database: PostgreSQL with Prisma ORM
- Authentication: JWT with refresh tokens
- Real-time: Socket.io for live updates
- File Upload: AWS S3
- Email: SendGrid
- Payment: Stripe integration
- Testing: Jest and React Testing Library
- CI/CD: GitHub Actions
- Deployment: Docker + Kubernetes""",
            
            "📱 Mobile App with Backend": """Project: Cross-Platform Mobile Application
- Framework: React Native / Flutter
- State Management: Redux / Provider
- Backend: Firebase / Custom API
- Database: Firestore / PostgreSQL
- Authentication: Firebase Auth / OAuth2
- Push Notifications: FCM
- Offline Support: Local SQLite
- Analytics: Google Analytics
- Crash Reporting: Sentry
- App Store Deployment""",
            
            "🤖 AI/ML Pipeline": """Project: Machine Learning Pipeline
- Data Collection: Web scraping / API integration
- Data Storage: AWS S3 / Google Cloud Storage
- Data Processing: Apache Spark / Pandas
- Feature Engineering: Automated feature extraction
- Model Training: TensorFlow / PyTorch
- Experiment Tracking: MLflow / Weights & Biases
- Model Serving: TensorFlow Serving / FastAPI
- Monitoring: Prometheus + Grafana
- A/B Testing: Custom framework
- Auto-retraining: Scheduled pipelines"""
        }
        
        template_name = item.text()
        if template_name in template_map:
            self.project_plan_input.setPlainText(template_map[template_name])
            self.status_label.setText(f"📚 Loaded template: {template_name}")
    
    def generate_content(self):
        """Generate rules and workflows"""
        project_plan = self.project_plan_input.toPlainText().strip()
        
        if not project_plan:
            QMessageBox.warning(self, "Warning", "Please enter a project plan first!")
            return
        
        if not self.generator:
            QMessageBox.error(self, "Error", "Generator not initialized. Please check your API key.")
            return
        
        # Determine what to generate
        generate_rules = self.generate_rules_check.isChecked()
        generate_workflows = self.generate_workflows_check.isChecked()
        
        if not generate_rules and not generate_workflows:
            QMessageBox.warning(self, "Warning", "Please select at least one option to generate!")
            return
        
        # Get project type
        project_type = "auto"
        type_text = self.project_type_combo.currentText()
        if type_text != "Auto-Detect":
            type_map = {
                "Web Application": "web_app",
                "Mobile Application": "mobile_app",
                "API Service": "api_service",
                "Machine Learning": "ml_project",
                "Desktop Application": "desktop_app",
                "CLI Tool": "cli_tool",
                "Library/Package": "library",
                "Data Pipeline": "data_pipeline"
            }
            project_type = type_map.get(type_text, "auto")
        
        # Determine generation type
        if generate_rules and generate_workflows:
            generation_type = "both"
        elif generate_rules:
            generation_type = "rules"
        else:
            generation_type = "workflows"
        
        # Create and start thread
        self.thread = GeneratorThread(
            self.generator,
            project_plan,
            project_type,
            generation_type
        )
        
        self.thread.progress.connect(self.update_progress)
        self.thread.finished.connect(self.on_generation_finished)
        self.thread.error.connect(self.on_generation_error)
        
        # Update UI
        self.generate_button.setEnabled(False)
        self.progress_bar.show()
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        
        self.thread.start()
    
    def update_progress(self, message):
        """Update progress status"""
        self.status_label.setText(message)
    
    def on_generation_finished(self, result):
        """Handle generation completion"""
        self.generate_button.setEnabled(True)
        self.progress_bar.hide()
        
        # Process results
        if "rules" in result and "workflows" in result:
            self.generated_rules = result["rules"]
            self.generated_workflows = result["workflows"]
            self.display_rules(self.generated_rules)
            self.display_workflows(self.generated_workflows)
        elif isinstance(result, dict):
            # Check if it's rules or workflows
            if any(key.endswith("_rules") for key in result.keys()):
                self.generated_rules = result
                self.display_rules(result)
            else:
                self.generated_workflows = result
                self.display_workflows(result)
        
        self.status_label.setText("✅ Generation completed successfully!")
        self.status_label.setStyleSheet("color: #4CAF50; font-weight: bold;")
        
        # Auto-save if enabled
        if self.auto_save_check.isChecked():
            self.save_to_project()
    
    def on_generation_error(self, error):
        """Handle generation error"""
        self.generate_button.setEnabled(True)
        self.progress_bar.hide()
        
        self.status_label.setText(f"❌ Error: {error}")
        self.status_label.setStyleSheet("color: red; font-weight: bold;")
        
        QMessageBox.critical(self, "Generation Error", f"Failed to generate content:\n{error}")
    
    def display_rules(self, rules):
        """Display generated rules"""
        if not rules:
            return
        
        # Combine all rules for display
        display_text = "# Generated Rules\n\n"
        
        for rule_name, content in rules.items():
            display_text += f"## {rule_name.replace('_', ' ').title()}\n\n"
            display_text += content + "\n\n"
            display_text += "-" * 50 + "\n\n"
        
        self.rules_preview.setPlainText(display_text)
        self.output_tabs.setCurrentIndex(0)  # Switch to rules tab
        
        # Update files list
        self.files_list.clear()
        for rule_name in rules.keys():
            item = QListWidgetItem(f"📜 {rule_name}.md")
            self.files_list.addItem(item)
    
    def display_workflows(self, workflows):
        """Display generated workflows"""
        if not workflows:
            return
        
        # Combine all workflows for display
        display_text = "# Generated Workflows\n\n"
        
        for workflow_name, content in workflows.items():
            display_text += f"## {workflow_name.replace('_', ' ').title()}\n\n"
            display_text += content + "\n\n"
            display_text += "-" * 50 + "\n\n"
        
        self.workflows_preview.setPlainText(display_text)
        
        # Update files list
        for workflow_name in workflows.keys():
            item = QListWidgetItem(f"🔄 {workflow_name}.md")
            self.files_list.addItem(item)
    
    def copy_to_clipboard(self):
        """Copy current tab content to clipboard"""
        from PyQt6.QtWidgets import QApplication
        
        current_index = self.output_tabs.currentIndex()
        clipboard = QApplication.clipboard()
        
        if current_index == 0:  # Rules tab
            text = self.rules_preview.toPlainText()
        elif current_index == 1:  # Workflows tab
            text = self.workflows_preview.toPlainText()
        else:
            return
        
        if text:
            clipboard.setText(text)
            self.status_label.setText("📋 Copied to clipboard!")
    
    def export_files(self):
        """Export generated files"""
        if not self.generated_rules and not self.generated_workflows:
            QMessageBox.warning(self, "Warning", "No content to export!")
            return
        
        # Select output directory
        output_dir = QFileDialog.getExistingDirectory(
            self,
            "Select Export Directory",
            str(Path.home())
        )
        
        if not output_dir:
            return
        
        output_path = Path(output_dir)
        
        try:
            saved_files = []
            
            # Save rules
            if self.generated_rules:
                rules_dir = output_path / "rules"
                saved_files.extend(
                    self.generator.save_rules(self.generated_rules, rules_dir)
                )
            
            # Save workflows
            if self.generated_workflows:
                workflows_dir = output_path / "workflows"
                saved_files.extend(
                    self.generator.save_workflows(self.generated_workflows, workflows_dir)
                )
            
            QMessageBox.information(
                self,
                "Export Successful",
                f"Successfully exported {len(saved_files)} files to:\n{output_dir}"
            )
            
            self.status_label.setText(f"✅ Exported {len(saved_files)} files")
            
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export files:\n{str(e)}")
    
    def save_to_project(self):
        """Save generated content to current project"""
        if not self.generated_rules and not self.generated_workflows:
            QMessageBox.warning(self, "Warning", "No content to save!")
            return
        
        # Use current project directory or ask for one
        project_dir = Path.cwd()
        
        try:
            saved_files = []
            
            # Save rules to .windsurf/rules
            if self.generated_rules:
                rules_dir = project_dir / ".windsurf" / "rules"
                saved_files.extend(
                    self.generator.save_rules(self.generated_rules, rules_dir)
                )
            
            # Save workflows to .windsurf/workflows
            if self.generated_workflows:
                workflows_dir = project_dir / ".windsurf" / "workflows"
                saved_files.extend(
                    self.generator.save_workflows(self.generated_workflows, workflows_dir)
                )
            
            QMessageBox.information(
                self,
                "Save Successful",
                f"Successfully saved {len(saved_files)} files to project!"
            )
            
            self.status_label.setText(f"✅ Saved {len(saved_files)} files to project")
            
        except Exception as e:
            QMessageBox.critical(self, "Save Error", f"Failed to save files:\n{str(e)}")
    
    def load_project(self):
        """Load existing project plan"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Project Plan",
            str(Path.home()),
            "Text Files (*.txt *.md);;All Files (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.project_plan_input.setPlainText(content)
                self.status_label.setText(f"📂 Loaded project from {Path(file_path).name}")
            except Exception as e:
                QMessageBox.critical(self, "Load Error", f"Failed to load file:\n{str(e)}")
    
    def clear_output(self):
        """Clear all output"""
        self.rules_preview.clear()
        self.workflows_preview.clear()
        self.files_list.clear()
        self.generated_rules = {}
        self.generated_workflows = {}
        self.status_label.setText("🗑️ Output cleared")
    
    def show_settings(self):
        """Show settings dialog"""
        QMessageBox.information(
            self,
            "Settings",
            "Settings panel coming soon!\n\n"
            "You can configure:\n"
            "- API settings\n"
            "- Default templates\n"
            "- Output formats\n"
            "- Auto-save options"
        )
