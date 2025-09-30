# Magi-Gen User Guide

Welcome to Magi-Gen, an AI-powered tool to automatically generate Task-Magic file structures from your project plans.

## Installation

Follow these steps to get the application running on your local machine.

### 1. Prerequisites

- Python 3.10 or newer
- Access to the Google Gemini API

### 2. Clone the Repository

```bash
git clone <repository-url>
cd Magi-Gen
```

### 3. Create a Virtual Environment

It is highly recommended to use a virtual environment to manage dependencies.

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
```

### 4. Install Dependencies

Install all the required Python packages.

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

- Copy the example environment file `.env.example` to a new file named `.env`.
- Open the `.env` file and replace `"YOUR_API_KEY_HERE"` with your actual Google Gemini API key.

## How to Run

Once you have completed the installation steps, you can run the application with a single command:

```bash
python main.py
```

This will launch the Magi-Gen graphical user interface.

## How to Use

1.  **Enter Your Plan**: In the text box on the left, type or paste your high-level project plan.
2.  **Generate**: Click the "Generate Task-Magic Structure" button.
3.  **Monitor**: Watch the "Agent's Thinking Process" console at the bottom to see the AI analyze, generate, and critique the files.
4.  **Review**: Once the process is complete, the generated file structure will appear in the tree view on the right. You can click on any file to see its content.
5.  **Find Your Files**: The generated `.ai` directory will be saved in the `output` folder within the project directory.
