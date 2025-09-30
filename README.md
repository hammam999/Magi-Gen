<div align="center">
  
  ![Magi-Gen Banner](assets/banner.svg)
  
  # 🪄 **Magi-Gen**
  ### AI-Powered Task-Magic File Generator
  
  [![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![PyQt6](https://img.shields.io/badge/PyQt6-GUI-green?style=for-the-badge&logo=qt&logoColor=white)](https://www.riverbankcomputing.com/software/pyqt/)
  [![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-purple?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
  [![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
  [![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)](https://github.com/yourusername/magi-gen)
  
  <p align="center">
    <a href="#-features">Features</a> •
    <a href="#-installation">Installation</a> •
    <a href="#-usage">Usage</a> •
    <a href="#-architecture">Architecture</a> •
    <a href="#-contributing">Contributing</a>
  </p>
  
  ---
  
  <img src="assets/logo.svg" width="120" alt="Magi-Gen Logo">
  
</div>

## 📖 **Overview**

**Magi-Gen** is an autonomous AI agent that transforms high-level project plans into structured Task-Magic file systems. It analyzes your project ideas and automatically generates organized file structures ready for use with AI coding assistants like Cursor and Windsurf.

### 🎯 **Why Magi-Gen?**

- **🚀 Accelerate Development**: Convert ideas to structured tasks in seconds
- **🧩 Perfect Integration**: Seamlessly works with Task-Magic workflow
- **🤖 Multi-Agent Intelligence**: Leverages specialized AI agents for optimal results
- **📚 Learning System**: Improves over time by learning from past projects
- **⚡ Lightning Fast**: Powered by Google's Gemini Flash 2.0

---

## ✨ **Features**

<table>
  <tr>
    <td align="center" width="33%">
      <img src="https://img.icons8.com/fluency/96/artificial-intelligence.png" width="60">
      <br><b>Multi-Agent System</b>
      <br><sub>Specialized agents for planning, generation, and quality assurance</sub>
    </td>
    <td align="center" width="33%">
      <img src="https://img.icons8.com/fluency/96/brain.png" width="60">
      <br><b>Long-Term Memory</b>
      <br><sub>RAG-powered learning from previous projects</sub>
    </td>
    <td align="center" width="33%">
      <img src="https://img.icons8.com/fluency/96/loop.png" width="60">
      <br><b>Self-Improvement</b>
      <br><sub>Automatic critique and refinement loops</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <img src="https://img.icons8.com/fluency/96/template.png" width="60">
      <br><b>Modern GUI</b>
      <br><sub>Intuitive PyQt6 interface with real-time updates</sub>
    </td>
    <td align="center" width="33%">
      <img src="https://img.icons8.com/fluency/96/google-logo.png" width="60">
      <br><b>Gemini Integration</b>
      <br><sub>Powered by Google's latest AI models</sub>
    </td>
    <td align="center" width="33%">
      <img src="https://img.icons8.com/fluency/96/code.png" width="60">
      <br><b>PCTF Framework</b>
      <br><sub>Advanced prompt engineering system</sub>
    </td>
  </tr>
</table>

---

## 🚀 **Installation**

### **Prerequisites**

- Python 3.9 or higher
- Git
- Google Gemini API Key ([Get it here](https://makersuite.google.com/app/apikey))

### **Quick Start**

<details>
<summary>📋 <strong>Step-by-step Installation</strong></summary>

#### 1. Clone the repository
```bash
git clone https://github.com/yourusername/magi-gen.git
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('git clone https://github.com/yourusername/magi-gen.git')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

```bash
cd magi-gen
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('cd magi-gen')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

#### 2. Create virtual environment
```bash
python -m venv venv
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('python -m venv venv')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

**Activate virtual environment:**

**Linux/macOS:**
```bash
source venv/bin/activate
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('source venv/bin/activate')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

**Windows:**
```bash
venv\Scripts\activate
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('venv\\Scripts\\activate')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

#### 3. Install dependencies
```bash
pip install -r requirements.txt
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('pip install -r requirements.txt')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

#### 4. Set up environment variables
```bash
cp .env.example .env
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('cp .env.example .env')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

Then edit `.env` file and add your GEMINI_API_KEY:
```env
GEMINI_API_KEY=your-api-key-here
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('GEMINI_API_KEY=your-api-key-here')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

#### 5. Run the application
```bash
python main.py
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('python main.py')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy
  </button>
</div>

</details>

### **One-Line Installation** 🚀

For experienced users:
```bash
git clone https://github.com/yourusername/magi-gen.git && cd magi-gen && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && cp .env.example .env && echo "⚠️  Don't forget to add your GEMINI_API_KEY to .env file!" && python main.py
```
<div align="right">
  <button onclick="navigator.clipboard.writeText('git clone https://github.com/yourusername/magi-gen.git && cd magi-gen && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && cp .env.example .env && echo \"⚠️  Don\\'t forget to add your GEMINI_API_KEY to .env file!\" && python main.py')" style="background: none; border: none; cursor: pointer; font-size: 14px;">
    📋 Copy All
  </button>
</div>

---

## 💻 **Usage**

### **1. Launch the Application**

```bash
python main.py
```

### **2. Enter Your Project Plan**

Write a high-level description of your project in the input area:

```markdown
Create a web application for task management with:
- User authentication
- Task CRUD operations
- Real-time updates
- Dashboard with analytics
```

### **3. Generate Task-Magic Files**

Click **"Generate Task-Magic Files"** and watch as Magi-Gen:
- 🔍 Analyzes your requirements
- 📋 Creates structured plans
- 📁 Generates task files
- ✅ Validates the output

### **4. Advanced Prompt Generation**

Use the **"Generate Advanced AI Prompt"** feature to create optimized prompts following the PCTF framework:
- **P**ersona: Expert role assignment
- **C**ontext: Project environment details
- **T**ask: Clear objectives and deliverables
- **F**ormat: Structured output specifications

---

## 🏗️ **Architecture**

```mermaid
graph TB
    A[👤 User Input] --> B[🖥️ PyQt6 GUI]
    B --> C[🤖 Multi-Agent System]
    C --> D[📋 Planner Agent]
    C --> E[⚙️ Generator Agent]
    C --> F[🔍 Critic Agent]
    D --> G[📊 Task Analysis]
    E --> H[📁 File Generation]
    F --> I[✅ Quality Assurance]
    G --> J[🧠 RAG Memory]
    H --> J
    I --> J
    J --> K[🔍 FAISS Vector Store]
    H --> L[📄 Output Files]
    
    style A fill:#667eea,stroke:#333,stroke-width:2px,color:#fff
    style B fill:#764ba2,stroke:#333,stroke-width:2px,color:#fff
    style C fill:#f093fb,stroke:#333,stroke-width:2px,color:#fff
    style D fill:#f5576c,stroke:#333,stroke-width:2px,color:#fff
    style E fill:#f5576c,stroke:#333,stroke-width:2px,color:#fff
    style F fill:#f5576c,stroke:#333,stroke-width:2px,color:#fff
    style J fill:#4facfe,stroke:#333,stroke-width:2px,color:#fff
    style K fill:#00f2fe,stroke:#333,stroke-width:2px,color:#fff
    style L fill:#43e97b,stroke:#333,stroke-width:2px,color:#fff
```

### **System Flow**

The architecture follows a sophisticated multi-layered approach:

1. **🎯 Input Layer**: User provides project plans through PyQt6 interface
2. **🤖 Processing Layer**: Multi-agent system analyzes and processes requirements
3. **🧠 Memory Layer**: RAG system provides context from previous projects
4. **📁 Output Layer**: Structured Task-Magic files are generated

### **Key Innovations**

- **Real-time Threading**: Non-blocking UI with background processing
- **Self-Improvement Loop**: Agents learn from critique and feedback
- **PCTF Optimization**: Advanced prompt engineering with Gemini AI
- **Vector Memory**: Semantic search across project history

### **Core Components**

| Component | Description | Technology |
|-----------|-------------|------------|
| **UI Layer** | Modern desktop interface | PyQt6, Threading |
| **Agent System** | Multi-agent orchestration | AutoGen*, Gemini API |
| **Memory System** | Long-term learning | FAISS, Sentence Transformers |
| **File Generator** | Task-Magic file creation | Python, Markdown |
| **Prompt Engineer** | Advanced prompt optimization | PCTF Framework, Gemini |

*Currently using direct Gemini integration with multi-agent simulation

---

## 📁 **Project Structure**

```
magi-gen/
├── 📂 src/
│   ├── 🎨 ui/              # User interface components
│   │   └── main_window.py   # Main application window
│   ├── 🤖 agents/          # AI agent implementations
│   │   ├── multi_agent_system.py
│   │   ├── advanced_prompt_engineer.py
│   │   └── prompts.py
│   ├── 🧠 memory/          # Memory and RAG system
│   │   └── vector_store.py
│   ├── 📝 generator/       # File generation logic
│   │   └── file_generator.py
│   └── 🔧 utils/          # Utility functions
├── 🧪 tests/              # Unit tests
├── 🎨 assets/             # Icons and graphics
├── 📋 requirements.txt    # Python dependencies
├── 🔑 .env.example       # Environment variables template
└── 📖 README.md          # This file
```

---

## 🛠️ **Configuration**

### **Environment Variables**

Create a `.env` file in the project root:

```env
# Google Gemini API
GEMINI_API_KEY=your-api-key-here

# Application Settings
WINDOW_WIDTH=1200
WINDOW_HEIGHT=800
OUTPUT_DIR=generated_projects

# Memory System
MEMORY_DIR=.ai_memory
EMBEDDING_MODEL=all-MiniLM-L6-v2
```

### **Customization**

Modify `config.py` to adjust:
- Agent behaviors
- UI themes
- Generation templates
- Memory settings

---

## 🤝 **Contributing**

We welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add amazing feature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open a Pull Request**

### **Development Guidelines**

- Follow PEP 8 style guide
- Add unit tests for new features
- Update documentation
- Use meaningful commit messages

---

## 📊 **Roadmap**

- [x] Core multi-agent system
- [x] PyQt6 GUI implementation
- [x] Gemini API integration
- [x] PCTF prompt framework
- [x] Background threading for UI responsiveness
- [ ] Full AutoGen integration
- [ ] Cloud deployment option
- [ ] Plugin system for custom agents
- [ ] Web-based interface
- [ ] API endpoint for programmatic access

---

## 📄 **License**

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 **Acknowledgments**

- **Google Gemini** for powerful AI capabilities
- **PyQt6** for the robust GUI framework
- **FAISS** for efficient vector storage
- **Task-Magic** philosophy by iannuttall
- All contributors and users

---

## 📞 **Support**

- **Documentation**: [Wiki](https://github.com/yourusername/magi-gen/wiki)
- **Issues**: [GitHub Issues](https://github.com/yourusername/magi-gen/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/magi-gen/discussions)

---

<div align="center">
  
  ### Made with ❤️ by the Magi-Gen Team
  
  ⭐ **Star us on GitHub** — it helps!
  
  [Report Bug](https://github.com/yourusername/magi-gen/issues) • [Request Feature](https://github.com/yourusername/magi-gen/issues)
  
</div>


