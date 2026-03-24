# 🧠 AI Project Documentation Generator

AI-powered tool that automatically generates enterprise-grade project
documentation by analyzing source code, folder structure, and project
logic.

------------------------------------------------------------------------

## 🚀 Features

-   📂 Upload project ZIP
-   🧠 AI-powered documentation generation
-   🔐 Sensitive data sanitization
-   📊 Folder structure detection
-   📄 File summary generation
-   ⚙️ Functional flow analysis
-   🔒 Security & governance analysis
-   📥 Download generated README.md
-   📈 Execution metrics & token tracking

------------------------------------------------------------------------

## 🏗️ Architecture Overview

User Upload ZIP ↓ File Extraction ↓ File Processing ↓ Sanitization ↓
Hybrid AI Pipeline ↓ LLM Documentation Generation ↓ README.md Output

------------------------------------------------------------------------

## 📂 Project Structure

ai_doc_generator │ ├── code │ ├── app.py │ ├── core │ │ ├──
doc_generator.py │ │ ├── processor.py │ │ ├── prompts.py │ │ ├──
sanitizer.py │ │ └── workflow.py │ ├── utils │ │ ├── helpers.py │ │ └──
logger.py │ └── logs ├── requirements.txt └── structure.txt

------------------------------------------------------------------------

## ⚙️ Core Components

### app.py

Main Streamlit UI and orchestration layer.

### processor.py

Reads files, builds folder structure and summarizes files.

### sanitizer.py

Masks sensitive data before AI processing.

### workflow.py

Runs hybrid AI pipeline using multiple agents.

### doc_generator.py

Generates final README.md output.

------------------------------------------------------------------------

## 🚀 How to Run

### Install Dependencies

pip install -r requirements.txt

### Run Application

streamlit run code/app.py

------------------------------------------------------------------------

## 📦 Requirements

-   streamlit
-   python-dotenv
-   langchain
-   langgraph
-   openai
-   tiktoken
-   python-docx

------------------------------------------------------------------------

## 🎯 Use Cases

-   Project documentation generation
-   Codebase understanding
-   Architecture documentation
-   Developer onboarding
-   Enterprise documentation automation

------------------------------------------------------------------------

## 📫 Author

Sunesh\
AI & Intelligent Automation Solutions Builder
