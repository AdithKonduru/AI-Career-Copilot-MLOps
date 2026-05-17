# 🚀 AI Career Copilot – GenAI + MLOps Project

An end-to-end AI-powered Resume Analyzer and Career Guidance system built using Generative AI, RAG, FastAPI, Streamlit, ChromaDB, MLflow, Docker, and Ollama.

---

# 📌 Features

✅ Resume Upload (PDF)

✅ ATS Score Calculation

✅ AI-Powered Resume Analysis

✅ Missing Skills Detection

✅ Career Roadmap Suggestions

✅ Interview Questions Generation

✅ Suggested Projects

✅ Retrieval-Augmented Generation (RAG)

✅ Vector Search using ChromaDB

✅ MLflow Experiment Tracking

✅ Prometheus Monitoring

✅ Docker Containerization

---

# 🧠 Tech Stack

## Frontend
- Streamlit
- Plotly

## Backend
- FastAPI

## GenAI / NLP
- Ollama
- Llama3
- Sentence Transformers
- RAG Pipeline

## Vector Database
- ChromaDB

## MLOps
- MLflow
- Prometheus
- Docker

---

# 🏗️ Project Architecture

User Upload Resume → FastAPI Backend → PDF Parsing → Chunking → Embedding Generation → ChromaDB Storage → Retrieval → ATS Score Calculation → Ollama LLM Analysis → Streamlit Dashboard

---

# 📂 Folder Structure

```bash
career-copilot-mlops/
│
├── data/
├── src/
│   ├── api/
│   ├── frontend/
│   ├── models/
│   ├── monitoring/
│   ├── prompts/
│   ├── rag/
│   ├── utils/
│
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# 🚀 Run Locally

## Clone Repository

```bash
git clone <your-repo-url>
cd career-copilot-mlops
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows
```bash
venv\Scripts\activate
```

### Linux/Mac
```bash
source venv/bin/activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# 🚀 Run Backend

```bash
uvicorn src.api.main:app --reload --port 8001
```

---

# 🚀 Run Frontend

```bash
streamlit run src/frontend/app.py
```

---

# 🚀 Run MLflow

```bash
mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlartifacts --host 0.0.0.0 --port 5000
```

---

# 🚀 Run Ollama

```bash
ollama run llama3
```

---

# 📊 Future Improvements

- JWT Authentication
- Kubernetes Deployment
- CI/CD Pipeline
- AWS Deployment
- LangChain Integration
- PostgreSQL Integration
- Semantic Chunking
- Redis Caching

---

# 👨‍💻 Author

Adith Konduru