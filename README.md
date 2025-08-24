# AI_Agent_Research

This repository contains an AI agent research and implementation workspace. It provides a working blueprint for your first agent; from this foundation, you can adapt and extend it to build agents tailored to your interests and use cases.

## 📦 Project Structure (Top Level)

```
AI_Agent_Research/
    ├── .env
    ├── __pycache__
    ├── main.py
    ├── requirements.txt
    ├── research_output.txt
    ├── tools.py
    └── venv
```

## 🚀 Quick Start

### 1) Clone & Open in VS Code

```bash
# Fork this repo on GitHub first (or create an empty repo), then:
git clone <YOUR_REPO_URL>.git
cd AI_Agent_Research
code .
```

### 2) Create a Python virtual environment

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Run python file

```bash
python main.py
```

When you run this file, then it asks for the prompt on what you want to search about and gives the output by saving it to file.

## 🧰 Environment Variables

Create a `.env` file at the project root and add any required keys (examples):

```
# Example
OPENAI_API_KEY=...
AZURE_FORM_RECOGNIZER_ENDPOINT=...
AZURE_FORM_RECOGNIZER_KEY=...
```
