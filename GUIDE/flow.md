# ⚙️ Implementation Guide

Complete implementation, setup, testing, and deployment guide for the **Multi-Modal Enterprise RFP & Proposal Intelligence Engine**.

This document takes the project from **zero → running locally → fully deployed with Docker**.

---

# 📋 Table of Contents

- [Prerequisites](#-prerequisites)
- [Project Setup](#-project-setup)
- [Environment Configuration](#-environment-configuration)
- [Infrastructure Setup](#-infrastructure-setup)
- [Backend Setup](#-backend-setup)
- [Database Initialization](#-database-initialization)
- [Knowledge Base Setup](#-knowledge-base-setup)
- [Running the Application](#-running-the-application)
- [End-to-End Test](#-end-to-end-test)
- [Automated Tests](#-automated-tests)
- [Production Deployment](#-production-deployment)
- [Troubleshooting](#-troubleshooting)

---

# 🧰 Prerequisites

Make sure the following are installed:

| Tool                  | Version  |
| --------------------- | -------- |
| Git                   | 2.30+    |
| Docker                | 24+      |
| Docker Compose        | 2.20+    |
| Python                | 3.11+    |
| Node.js               | 18+      |
| npm                   | 9+       |
| Google Gemini API Key | Required |

Verify your environment:

```bash
git --version
docker --version
docker compose version
python3 --version
node -v
npm -v
```

You also need a Google Gemini API key.

---

# 📦 Project Setup

Clone the repository:

```bash
git clone <your-repo-url> rfp-intelligence-engine
cd rfp-intelligence-engine
```

Expected structure:

```text
rfp-intelligence-engine/
│
├── backend/
├── frontend/
├── data/
│
├── docker-compose.yml
├── docker-compose.prod.yml
├── .env.example
├── README.md
└── implement.md
```

Create the required storage directories:

```bash
mkdir -p data/uploads
mkdir -p data/artifacts
```

---

# 🔐 Environment Configuration

Create the environment file:

```bash
cp .env.example .env
```

Configure the required variables:

```env
PROJECT_NAME="Enterprise RFP Intelligence Engine"
ENVIRONMENT="development"
DEBUG=True

SECRET_KEY="your-secret-key"

GEMINI_API_KEY="your-gemini-api-key"

GEMINI_MODEL="gemini-1.5-pro"
GEMINI_FAST_MODEL="gemini-1.5-flash"
EMBEDDING_MODEL="text-embedding-004"

POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=rfp_admin
POSTGRES_PASSWORD=rfp_secret_password
POSTGRES_DB=rfp_engine

REDIS_HOST=localhost
REDIS_PORT=6379

UPLOAD_DIR="./data/uploads"
ARTIFACTS_DIR="./data/artifacts"

NEXT_PUBLIC_API_URL="http://localhost:8000/api/v1"
```

> **Important:** Never commit `.env` or API keys to GitHub.

---

# 🗄️ Infrastructure Setup

The application requires:

- PostgreSQL 16
- pgvector
- Redis 7

Start the development infrastructure:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

You should see PostgreSQL and Redis running.

---

# 🐍 Backend Setup

Move into the backend:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

### Linux / macOS

```bash
source .venv/bin/activate
```

### Windows

```powershell
.venv\Scripts\activate
```

Upgrade pip:

```bash
pip install --upgrade pip setuptools wheel
```

Install project dependencies:

```bash
pip install -e .
```

---

# 🗃️ Database Initialization

Initialize PostgreSQL and enable the pgvector extension:

```bash
python -m app.db.init_db
```

The initialization process creates the required database tables and vector infrastructure.

Expected result:

```text
Database tables & pgvector extension initialized successfully.
```

---

# 🧠 Knowledge Base Setup

The RAG system requires enterprise knowledge documents.

Seed the knowledge base:

```bash
python -m scripts.seed_knowledge
```

This process:

```text
Enterprise Documents
        ↓
Document Processing
        ↓
Text Extraction
        ↓
Embedding Generation
        ↓
pgvector Storage
        ↓
Semantic Retrieval
```

The seeded knowledge base contains domains such as:

- Security & Compliance
- Cloud Architecture
- Pricing & SLA

---

# 🚀 Running the Application

The application runs using three processes.

## 1. Celery Worker

Open Terminal 1:

```bash
cd backend
source .venv/bin/activate

celery -A app.worker.celery_app worker --loglevel=info
```

The worker should eventually report:

```text
ready
```

---

## 2. FastAPI Backend

Open Terminal 2:

```bash
cd backend
source .venv/bin/activate

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Backend:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

---

## 3. Next.js Frontend

Open Terminal 3:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend:

```text
http://localhost:3000
```

---

# 🔄 End-to-End Test

Once all three processes are running:

```text
Browser
   ↓
Next.js Dashboard
   ↓
FastAPI
   ↓
Redis
   ↓
Celery Worker
   ↓
Document Parser
   ↓
Requirement Extraction
   ↓
Specialist Agents
   ↓
RAG / pgvector
   ↓
Citation Verification
   ↓
Proposal Generation
   ↓
Human Approval
   ↓
PDF / DOCX Export
```

---

## 1. Open the Dashboard

Go to:

```text
http://localhost:3000
```

---

## 2. Upload an RFP

Upload a PDF or DOCX containing requirements such as:

```text
SECTION 3: MANDATORY REQUIREMENTS

3.1 The platform must guarantee AES-256 encryption at rest
    and provide SOC 2 Type II attestation.

3.2 Cloud deployment must support multi-region active-active
    architecture with RTO < 15 minutes and RPO < 1 minute.

3.3 Availability SLA must be 99.99% monthly with
    credit penalties for downtime.
```

---

## 3. Start the Pipeline

Click:

```text
Start Autonomous Pipeline
```

The system should execute:

```text
Document Parsing
      ↓
Requirement Extraction
      ↓
Domain Routing
      ↓
Parallel Specialist Agents
      ↓
Enterprise RAG
      ↓
Citation Verification
      ↓
Proposal Synthesis
      ↓
Human Approval
```

---

# 👁️ Verify Agent Execution

The dashboard should display the live execution state.

Expected stages:

| Stage                          | Purpose                   |
| ------------------------------ | ------------------------- |
| `PARSING`                    | Extract document content  |
| `REQUIREMENTS_EXTRACTED`     | Identify RFP requirements |
| `AGENT_ANALYSIS_IN_PROGRESS` | Run specialist agents     |
| `PENDING_HUMAN_APPROVAL`     | Wait for reviewer         |
| `APPROVED`                   | Proposal authorized       |
| `COMPLETED`                  | Artifacts generated       |

---

# 🔎 Review Generated Results

After processing, inspect:

### Executive Summary

Review the generated proposal overview.

### Compliance Matrix

Verify:

- Requirement
- Response
- Evidence
- Citation
- Confidence
- Compliance status

### Risk Matrix

Review:

- Identified risks
- Severity
- Impact
- Mitigation
- Supporting evidence

### Citations

Every important generated claim should reference supporting enterprise knowledge.

---

# 👤 Human Approval

The proposal must pass the human approval stage.

Review the generated:

```text
Compliance Matrix
Risk Matrix
Citation Evidence
Generated Responses
```

Add reviewer notes and authorize the proposal.

Once approved:

```text
Authorize Proposal
        ↓
Proposal Compilation
        ↓
PDF / DOCX / Markdown
```

---

# 📄 Generated Artifacts

The system generates:

```text
data/
├── uploads/
│
└── artifacts/
    ├── proposal.md
    ├── proposal.docx
    └── proposal.pdf
```

---

# 🧪 Automated Tests

Run the evaluation suite:

```bash
cd backend
source .venv/bin/activate

pytest -v tests/test_evaluation_pipeline.py
```

The tests validate:

- RAG retrieval grounding
- Semantic retrieval quality
- Specialist agent citations
- Anti-hallucination behavior
- Proposal generation

Expected result:

```text
2 passed
```

---

# 🐳 Production Deployment

The complete application can be deployed using Docker Compose.

From the project root:

```bash
docker compose -f docker-compose.prod.yml up --build -d
```

Check service status:

```bash
docker compose -f docker-compose.prod.yml ps
```

Expected services:

```text
PostgreSQL
Redis
FastAPI
Celery Worker
Next.js
```

---

# 🌐 Production URLs

| Service           | URL                            |
| ----------------- | ------------------------------ |
| Web Application   | `http://localhost:3000`      |
| API               | `http://localhost:8000`      |
| API Documentation | `http://localhost:8000/docs` |

---

# 🛑 Stop Production Services

```bash
docker compose -f docker-compose.prod.yml down
```

To remove containers and volumes:

```bash
docker compose -f docker-compose.prod.yml down -v
```

> Use `-v` carefully because it removes persistent database volumes.

---

# 🔧 Troubleshooting

## pgvector Error

If you see:

```text
type "vector" does not exist
```

Make sure the PostgreSQL container uses a pgvector-enabled image.

You can manually enable the extension:

```bash
docker exec -it rfp_postgres \
psql -U rfp_admin -d rfp_engine \
-c "CREATE EXTENSION IF NOT EXISTS vector;"
```

Then initialize the database again:

```bash
python -m app.db.init_db
```

---

## Celery Worker Not Processing Tasks

Check Redis:

```bash
docker compose ps
```

Then restart the worker:

```bash
celery -A app.worker.celery_app worker --loglevel=info
```

Make sure the Redis configuration in `.env` matches the running Redis service.

---

## Frontend Cannot Connect to Backend

Check:

```env
NEXT_PUBLIC_API_URL="http://localhost:8000/api/v1"
```

Then restart Next.js:

```bash
npm run dev
```

Also verify:

```text
http://localhost:8000/docs
```

is accessible.

---

## WeasyPrint Error

If PDF generation fails because of missing system libraries, install the required rendering dependencies.

### Ubuntu / Debian

```bash
sudo apt-get update

sudo apt-get install -y \
libpango-1.0-0 \
libharfbuzz0b \
libpangoft2-1.0-0 \
libpangocairo-1.0-0 \
libcairo2 \
libgdk-pixbuf-2.0-0 \
shared-mime-info
```

Docker deployment is recommended when you want a consistent environment.

---

# ✅ Complete Startup Checklist

Use this checklist when setting up the project on a new machine:

```text
[ ] Install Git
[ ] Install Docker
[ ] Install Python 3.11+
[ ] Install Node.js 18+
[ ] Clone repository
[ ] Create .env
[ ] Add Gemini API key
[ ] Start PostgreSQL
[ ] Start Redis
[ ] Create Python environment
[ ] Install backend dependencies
[ ] Initialize database
[ ] Seed knowledge base
[ ] Start Celery
[ ] Start FastAPI
[ ] Start Next.js
[ ] Open dashboard
[ ] Upload RFP
[ ] Run autonomous pipeline
[ ] Review citations
[ ] Complete HITL approval
[ ] Generate proposal
[ ] Run evaluation tests
```

---

# 🎯 Implementation Flow

The complete implementation can be summarized as:

```text
SETUP
  ↓
INFRASTRUCTURE
  ↓
DATABASE
  ↓
KNOWLEDGE BASE
  ↓
BACKEND
  ↓
CELERY
  ↓
FRONTEND
  ↓
RFP UPLOAD
  ↓
MULTI-AGENT PIPELINE
  ↓
RAG + CITATION VERIFICATION
  ↓
HUMAN APPROVAL
  ↓
PROPOSAL EXPORT
  ↓
EVALUATION
  ↓
PRODUCTION DEPLOYMENT
```

---

If You want to clear the all the logs and make a new database

```
docker exec -it rfp_postgres psql -U rfp_admin -d rfp_engine -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"
```

# 🏁 Done

If all steps above succeed, the **Multi-Modal Enterprise RFP & Proposal Intelligence Engine** is fully operational locally and can be deployed as a complete Dockerized production stack.
