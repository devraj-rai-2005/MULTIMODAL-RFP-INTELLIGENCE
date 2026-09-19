# Implementation & Zero-to-One Deployment Guide

This guide walks anyone through setting up, configuring, running, and testing the **Multi-Modal Enterprise RFP & Proposal Intelligence Engine** from a clean machine from scratch.

---

## 1. System Prerequisites

Ensure the host machine has the following tools installed:

| Tool                            | Minimum Version  | Installation Verification                     |
| ------------------------------- | ---------------- | --------------------------------------------- |
| **Git**                   | 2.30+            | `git --version`                             |
| **Docker Engine**         | 24.0+            | `docker --version`                          |
| **Docker Compose**        | 2.20+            | `docker compose version`                    |
| **Python**                | 3.11+            | `python3 --version`                         |
| **Node.js**               | 18.0+            | `node -v`                                   |
| **npm**                   | 9.0+             | `npm -v`                                    |
| **Google Gemini API Key** | Google AI Studio | [Get an API key](https://aistudio.google.com/) |

---

## 2. Repository Setup & Directory Layout

Clone or unpack your repository into a workspace directory:

```bash
git clone <your-repo-url> rfp-intelligence-engine
cd rfp-intelligence-engine
```

Verify the project structure matches:

```text
rfp-intelligence-engine/
├── .env.example
├── docker-compose.yml
├── docker-compose.prod.yml
├── README.md
├── implement.md
├── backend/
│   ├── pyproject.toml
│   ├── Dockerfile
│   ├── app/
│   ├── scripts/
│   └── tests/
└── frontend/
    ├── package.json
    ├── tsconfig.json
    ├── Dockerfile
    └── src/
```

Create storage directories for uploaded files and compiled artifacts:

```bash
mkdir -p data/uploads data/artifacts
```

---

## 3. Environment Variables Configuration

Copy the sample environment file:

```bash
cp .env.example .env
```

Open `.env` in an editor and set your active credentials:

```env
# Core Settings
PROJECT_NAME="Enterprise RFP Intelligence Engine"
ENVIRONMENT="development"
DEBUG=True
API_V1_STR="/api/v1"
SECRET_KEY="generate-a-32-character-secret-key-here"

# Google Gemini / Google GenAI SDK
GEMINI_API_KEY=key 
GEMINI_MODEL="gemini-1.5-pro"
GEMINI_FAST_MODEL="gemini-1.5-flash"
EMBEDDING_MODEL="text-embedding-004"

# PostgreSQL + pgvector
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=rfp_admin
POSTGRES_PASSWORD=rfp_secret_password
POSTGRES_DB=rfp_engine

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379

# Storage Mounts
UPLOAD_DIR="./data/uploads"
ARTIFACTS_DIR="./data/artifacts"

# Frontend Environment
NEXT_PUBLIC_API_URL="http://localhost:8000/api/v1"
```

---

## 4. Launching Development Infrastructure (PostgreSQL & Redis)

Start PostgreSQL 16 (with pgvector pre-configured) and Redis 7 in detached mode:

```bash
docker compose up -d
```

Verify both containers are running and healthy:

```bash
docker ps --filter "name=rfp_"
```

Expected output:

```text
CONTAINER ID   IMAGE                    COMMAND                  STATUS                   PORTS
xxxxxxxxxxxx   pgvector/pgvector:pg16   "docker-entrypoint.s…"   Up (healthy) 5432/tcp    0.0.0.0:5432->5432/tcp
yyyyyyyyyyyy   redis:7-alpine           "docker-entrypoint.s…"   Up (healthy) 6379/tcp    0.0.0.0:6379->6379/tcp
```

---

## 5. Backend Setup & Data Seeding

### 5.1 Create and Activate Python Virtual Environment

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
```

### 5.2 Install Python Dependencies

```bash
pip install -e .
```

**Note:** On Linux systems without system graphics/cairo packages, install WeasyPrint runtime libraries if needed:

```bash
# Ubuntu / Debian:
sudo apt-get update && sudo apt-get install -y \
  libpango-1.0-0 \
  libharfbuzz0b \
  libpangoft2-1.0-0 \
  libpangocairo-1.0-0 \
  libcairo2 \
  libgdk-pixbuf-2.0-0 \
  shared-mime-info

# macOS (via Homebrew):
brew install pango cairo gdk-pixbuf libffi
```

### 5.3 Initialize Database Schema & Vector Extension

Run the database initialization script to create tables and activate pgvector:

```bash
python -m app.db.init_db
```

Output:

```text
Database tables & pgvector extension initialized successfully.
```

### 5.4 Seed Enterprise Knowledge Base & Generate Embeddings

Populate the pgvector database with verified enterprise compliance, security, cloud topology, and SLA documentation:

```bash
python -m scripts.seed_knowledge
```

Output:

```text
Seeding enterprise knowledge base documents and embeddings...
Ingested: 'Enterprise Security & Compliance Whitepaper' [ID: 1] with category SECURITY_COMPLIANCE
Ingested: 'Cloud Infrastructure & High Availability Architecture' [ID: 2] with category CLOUD_ARCHITECTURE
Ingested: 'Master Services Agreement & SLA Pricing Matrix' [ID: 3] with category PRICING_SLA

Executing verification vector search for 'SOC 2 encryption and key management'...
 -> Found match: [Enterprise Security & Compliance Whitepaper] (Score: 0.8...)
```

---

## 6. Running the Application Locally

You will use three independent terminal windows.

### Terminal 1: Background Multi-Agent Worker (Celery + Redis)

```bash
cd backend
source .venv/bin/activate
celery -A app.worker.celery_app worker --loglevel=info
```

**Verify:** Worker registers tasks and prints `[celery@<host>] ready`.

### Terminal 2: API & SSE Server (FastAPI)

```bash
cd backend
source .venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Verify:** Server starts at `http://0.0.0.0:8000`.

Test interactive API docs in your browser:

```text
http://localhost:8000/docs
```

### Terminal 3: Enterprise Web Dashboard (Next.js 14)

```bash
cd frontend
npm install
npm run dev
```

**Verify:** Next.js runs on:

```text
http://localhost:3000
```

---

## 7. Verifying the End-to-End Workflow

Open:

```text
http://localhost:3000
```

In the **Client / Issuer Name** field, type:

```text
Vanguard Financial Systems
```

Prepare a test text file named `test_rfp.docx` or `test_rfp.pdf` (or use any real enterprise proposal document) containing text such as:

```text
SECTION 3: MANDATORY REQUIREMENTS
3.1 The platform must guarantee AES-256 encryption at rest and provide SOC 2 Type II attestation.
3.2 Cloud deployment must run multi-region active-active with RTO < 15 minutes and RPO < 1 minute.
3.3 Availability SLA must be 99.99% monthly with credit penalties for downtime.
```

Upload the file into the drag-and-drop dropzone.

Click **Start Autonomous Pipeline**.

Watch the **Live Execution Stepper**:

- `Document Ingestion & Parsing (PARSING)`
- `Sequential Requirements Extractor (REQUIREMENTS_EXTRACTED)`
- `Parallel Domain Specialists & RAG (AGENT_ANALYSIS_IN_PROGRESS)`
- `Proposal Synthesis & Citation Verification (PENDING_HUMAN_APPROVAL)`

### Inspect Output

Check the:

- Synthesized Executive Summary
- Compliance Matrix with verified source citations
- Risk Matrix

### Human-in-the-Loop Sign-Off

1. Enter compliance sign-off notes in the approval drawer.
2. Click **Authorize Proposal**.
3. Click **Download PDF** and **Download DOCX** to inspect the generated production artifacts.

---

## 8. Running Automated Grounding & Evaluation Tests

Run the test suite to mathematically audit RAG retrieval precision, anti-hallucination compliance, and citation accuracy:

```bash
cd backend
source .venv/bin/activate
pytest -v tests/test_evaluation_pipeline.py
```

Expected result:

```text
tests/test_evaluation_pipeline.py::test_knowledge_base_retrieval_grounding PASSED
tests/test_evaluation_pipeline.py::test_specialist_agent_citation_accuracy PASSED
========================= 2 passed in 4.xxs =========================
```

---

## 9. Full Production Deployment (Docker Compose)

To build and run all 5 services simultaneously in isolated production containers:

```bash
# From the project root:
docker compose -f docker-compose.prod.yml up --build -d
```

Check the status of all containers:

```bash
docker compose -f docker-compose.prod.yml ps
```

All five services should report **Up**:

- `rfp_postgres_prod` on port `5432`
- `rfp_redis_prod` on port `6379`
- `rfp_backend_prod` on port `8000`
- `rfp_worker_prod` (background Celery instance)
- `rfp_frontend_prod` on port `3000`

Access the system at:

```text
Web App:       http://localhost:3000
REST API:      http://localhost:8000
Swagger Docs:  http://localhost:8000/docs
```

To stop all services:

```bash
docker compose -f docker-compose.prod.yml down
```

---

## 10. Troubleshooting & FAQ

### WeasyPrint / `dlopen()` error: library not loaded

**Cause:** Operating system is missing Pango/Cairo C-libraries.

**Fix:** Install the system graphics packages detailed in Step 5.2. Alternatively, run inside Docker (`docker-compose.prod.yml`) where these libraries are pre-configured.

### pgvector extension error: type "vector" does not exist

**Cause:** The database was initialized without the pgvector extension.

**Fix:**

```bash
docker exec -it rfp_postgres psql -U rfp_admin -d rfp_engine -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

Then re-run:

```bash
python -m app.db.init_db
```

### SSE Stream drops or fails to connect

**Cause:** The Next.js frontend cannot reach the backend URL or CORS is blocked.

**Fix:** Verify `NEXT_PUBLIC_API_URL` in `.env` is set to:

```text
http://localhost:8000/api/v1
```

Also verify that port `8000` is accessible.

---

## Command to Create the File

Run this from your project root:

```bash
# Paste the content above into implement.md or verify it exists:
ls -la implement.md
```
