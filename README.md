# 🚀 Multi-Modal Enterprise RFP & Proposal Intelligence Engine

An autonomous, multi-agent AI engine that ingests, parses, evaluates, and drafts **audit-ready enterprise RFP responses** using Google GenAI, PostgreSQL + pgvector, Celery, FastAPI, and Next.js 14.

---

## 🧠 Key Highlights

- 📄 **Multi-Modal Document Parsing** — Processes complex PDF and DOCX documents while preserving hierarchy, tables, and page metadata.
- 🔀 **Intelligent Requirement Routing** — Extracts requirements and routes them into specialized domains such as `SECURITY_COMPLIANCE`, `CLOUD_ARCHITECTURE`, and `PRICING_SLA`.
- 🤖 **Parallel Specialist Agents** — Multiple domain-specific agents execute concurrently using RAG over private enterprise knowledge.
- 🔎 **Vector Search with pgvector** — Uses dense embeddings for semantic retrieval from enterprise documents.
- 🛡️ **Anti-Hallucination Verification** — An adversarial citation verifier checks generated claims against retrieved source evidence.
- 👤 **Human-in-the-Loop Approval** — Compliance officers can review risks, citations, and recommendations before authorization.
- 📑 **Multi-Format Proposal Export** — Generates Markdown, DOCX, and print-ready PDF proposals.
- ⚡ **Asynchronous Execution** — Celery + Redis handles long-running agent workflows without blocking the API.
- 📡 **Real-Time Progress** — Server-Sent Events (SSE) stream agent execution states to the dashboard.

---

# 🏗️ Architecture

```text
                    ┌──────────────────────┐
                    │   RFP Upload         │
                    │   PDF / DOCX         │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   FastAPI Backend    │
                    │   Ingestion API      │
                    └──────────┬───────────┘
                               │
                         Enqueue Task
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Redis Broker      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Celery Worker      │
                    └──────────┬───────────┘
                               │
                               ▼
                 ┌─────────────────────────────┐
                 │  Document Parser            │
                 │  Text / Layout / Tables     │
                 └──────────────┬──────────────┘
                                │
                                ▼
                 ┌─────────────────────────────┐
                 │ Sequential Agent            │
                 │ Requirement Extraction      │
                 │ + Domain Routing             │
                 └──────────────┬──────────────┘
                                │
                                ▼
              ┌────────────────────────────────────┐
              │      Parallel Specialist Agents     │
              │                                    │
              │ ┌────────────────────────────────┐ │
              │ │ Security & Compliance Agent    │ │
              │ ├────────────────────────────────┤ │
              │ │ Cloud Architecture Agent       │ │
              │ ├────────────────────────────────┤ │
              │ │ Pricing & SLA Agent             │ │
              │ └────────────────────────────────┘ │
              └─────────────────┬──────────────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │ PostgreSQL +         │
                    │ pgvector             │
                    │ Semantic RAG Search  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Citation Verifier    │
                    │ Grounding Check      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Proposal Generator   │
                    │ Matrix + Summary     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Export Service       │
                    │ PDF / DOCX / MD      │
                    └──────────┬───────────┘
                               │
                               ▼
              ┌──────────────────────────────────┐
              │      Next.js Enterprise UI       │
              │                                  │
              │ • Live Agent Stepper             │
              │ • Compliance Matrix              │
              │ • Citation Badges                │
              │ • Risk Assessment                │
              │ • HITL Approval                  │
              │ • Proposal Downloads             │
              └──────────────────────────────────┘
```

---

# 🛠️ Tech Stack

### AI & Agent System

- Google GenAI SDK
- Gemini 1.5 Pro
- Gemini 1.5 Flash
- `text-embedding-004`
- Multi-agent orchestration
- Retrieval-Augmented Generation (RAG)
- Structured LLM outputs

### Backend

- FastAPI
- Uvicorn
- Pydantic v2
- Pydantic Settings
- SQLAlchemy 2.0
- AsyncPG

### Data & Infrastructure

- PostgreSQL 16
- pgvector
- Redis 7
- Celery 5
- Docker
- Docker Compose

### Document Processing

- PyPDF
- python-docx
- WeasyPrint
- Jinja2

### Frontend

- Next.js 14
- App Router
- TypeScript
- Tailwind CSS
- Lucide Icons
- Server-Sent Events

---

# 📁 Repository Structure

```text
.
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── base_agent.py
│   │   │   ├── citation_verifier.py
│   │   │   ├── orchestrator.py
│   │   │   └── specialists.py
│   │   │
│   │   ├── api/
│   │   │   ├── endpoints/
│   │   │   │   ├── proposals.py
│   │   │   │   └── rfps.py
│   │   │   └── router.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── telemetry.py
│   │   │
│   │   ├── db/
│   │   │   ├── base.py
│   │   │   ├── init_db.py
│   │   │   └── session.py
│   │   │
│   │   ├── models/
│   │   │   ├── enums.py
│   │   │   ├── knowledge.py
│   │   │   ├── proposal.py
│   │   │   └── rfp.py
│   │   │
│   │   ├── schemas/
│   │   │   └── agent_schemas.py
│   │   │
│   │   ├── services/
│   │   │   ├── document_parser.py
│   │   │   ├── embedding_service.py
│   │   │   ├── export_service.py
│   │   │   ├── knowledge_service.py
│   │   │   └── proposal_generator.py
│   │   │
│   │   ├── worker/
│   │   │   ├── celery_app.py
│   │   │   └── tasks.py
│   │   │
│   │   └── main.py
│   │
│   ├── scripts/
│   │   ├── seed_knowledge.py
│   │   ├── test_agents.py
│   │   └── test_proposal_generation.py
│   │
│   ├── tests/
│   │   └── test_evaluation_pipeline.py
│   │
│   ├── Dockerfile
│   └── pyproject.toml
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   └── page.tsx
│   │   │
│   │   ├── components/
│   │   │   ├── AgentStepper.tsx
│   │   │   ├── HitlApprovalDrawer.tsx
│   │   │   └── MatrixViewer.tsx
│   │   │
│   │   ├── lib/
│   │   │   └── api.ts
│   │   │
│   │   └── types/
│   │       └── index.ts
│   │
│   ├── Dockerfile
│   ├── package.json
│   └── tsconfig.json
│
├── docker-compose.yml
├── docker-compose.prod.yml
└── .env.example
```

---

# ⚡ Quickstart

## 1. Prerequisites

Make sure you have:

- Python 3.11+
- Node.js 18+
- npm
- Docker
- Docker Compose
- Google Gemini API Key

---

## 2. Configure Environment

Copy the environment template:

```bash
cp .env.example .env
```

Add your Gemini API key:

```env
GEMINI_API_KEY="your-gemini-api-key"
```

---

## 3. Start Infrastructure

Start PostgreSQL and Redis:

```bash
docker compose up -d
```

---

## 4. Setup Backend

```bash
cd backend

python3 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip
pip install -e .
```

Initialize the database:

```bash
python -m app.db.init_db
```

Seed the enterprise knowledge base:

```bash
python -m scripts.seed_knowledge
```

---

## 5. Start Celery Worker

Open a new terminal:

```bash
cd backend
source .venv/bin/activate

celery -A app.worker.celery_app worker --loglevel=info
```

---

## 6. Start FastAPI

Open another terminal:

```bash
cd backend
source .venv/bin/activate

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

API documentation:

```text
http://localhost:8000/docs
```

---

## 7. Start Frontend

Open another terminal:

```bash
cd frontend

npm install
npm run dev
```

Open:

```text
http://localhost:3000
```

---

# 🔬 Automated Evaluation

The project includes automated evaluation for retrieval grounding and citation accuracy.

Run:

```bash
cd backend

source .venv/bin/activate

pytest -v tests/test_evaluation_pipeline.py
```

The evaluation validates:

### Retrieval Grounding

Checks whether domain-specific queries retrieve sufficiently relevant enterprise knowledge.

### Citation Accuracy

Checks whether generated claims are supported by the retrieved enterprise documents.

### Hallucination Detection

Flags unsupported claims and prevents ungrounded information from reaching the final proposal.

---

# 👤 Human-in-the-Loop Workflow

The system does not blindly submit generated proposals.

```text
RFP
 │
 ▼
AI Analysis
 │
 ▼
Specialist Agents
 │
 ▼
Citation Verification
 │
 ▼
Risk / Compliance Matrix
 │
 ▼
Human Review
 │
 ├── Reject / Request Changes
 │
 └── Approve
       │
       ▼
 Proposal Export
```

Human reviewers can:

- Review compliance requirements
- Inspect supporting citations
- Review identified risks
- Add notes
- Approve or reject the proposal
- Authorize final export

---

# 📦 Production Deployment

Build and start the complete stack:

```bash
docker compose -f docker-compose.prod.yml up --build -d
```

Production services include:

```text
PostgreSQL
Redis
FastAPI
Celery
Next.js
```

### Services

| Service | URL |
|---|---|
| Frontend | `http://localhost:3000` |
| Backend API | `http://localhost:8000` |
| OpenAPI Docs | `http://localhost:8000/docs` |

---

# 🔐 Core Design Principles

### Grounded AI

Every important generated claim should be backed by retrieved enterprise knowledge.

### Specialized Agents

Instead of one general-purpose agent, the system delegates domain-specific reasoning to specialized agents.

### Auditability

Requirements, generated responses, citations, risks, and human decisions remain traceable.

### Human Authorization

AI prepares and evaluates the proposal, but final authorization remains with a human reviewer.

### Asynchronous Processing

Heavy document and agent workflows run through Celery workers rather than blocking API requests.

---

# 🚀 End-to-End Workflow

```text
Upload RFP
    ↓
Parse PDF / DOCX
    ↓
Extract Requirements
    ↓
Classify Domains
    ↓
Run Specialist Agents
    ↓
Retrieve Enterprise Knowledge
    ↓
Generate Evidence-Based Responses
    ↓
Verify Citations
    ↓
Build Compliance & Risk Matrix
    ↓
Human Approval
    ↓
Generate Proposal
    ↓
Export PDF / DOCX / Markdown
```

---

# 🎯 Project Goal

The goal of this project is to demonstrate how an enterprise-grade AI system can combine:

**LLMs + Multi-Agent Systems + RAG + Vector Search + Document Intelligence + Async Processing + Human Oversight**

into a single production-oriented RFP and proposal automation platform.

---

## ⭐ If you find this project useful

Give the repository a ⭐ and feel free to explore the implementation.