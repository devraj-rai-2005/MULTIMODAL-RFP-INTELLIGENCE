Bro, I want you to act as my **AI Engineering mentor, senior developer, and project reviewer**.

These should NOT be simple tutorial projects or CRUD applications.

project must feel like a **real-world AI product**

## 🎯 Main Goal

For project, help me build a complete system from:

**Idea → Environment → Backend → Agents → Tools → Memory → RAG → Database → APIs → Frontend → Observability → Testing → Docker → Deployment → Documentation**

You will write and build the code by yourself i am just telling you that it is done go towards the next step

You will act as my **senior AI Engineer who is helping making a complete project for me.**.

Do NOT dump the entire project code at once, do it every step wise of phases.


# PROJECT 2 Multi-Modal Enterprise RFP & Proposal Intelligence Engine — Google ADK

```
I'm building Project a Multi-Modal Enterprise RFP & Proposal Intelligence Engine using
Google ADK.

CONCEPT: The user uploads an enterprise Request for Proposal (complex
PDF/DOCX with questionnaires, SLA matrices, and compliance mandates) along
with private knowledge base documents (SOC2 reports, whitepapers, past
bids). A team of ADK agents parses requirements, extracts technical
constraints, orchestrates grounded citation-backed answers, verifies
compliance boundaries, and compiles an exportable proposal document with
mandatory HITL sign-off on commitments.

REQUIRED CAPABILITIES TO DEMONSTRATE:
- ADK SequentialAgent (Document Shredding → Requirement Extraction →
  Section Routing → Draft Generation → Citation Verification → Artifact Assembly)
- ADK ParallelAgent (concurrently answer across distinct domains:
  Security/Compliance Agent, Cloud Architecture Agent, Pricing/SLA Agent)
- Long-Context Vision/Multimodal Handling: Native ingestion of architectural
  flowcharts, pricing tables, and dense compliance forms via Gemini in ADK.
- Tool Calling & Grounded Retrieval: Vector search over private knowledge
  bases, strict citation checking tool (verifies every drafted answer points
  to a verifiable internal document snippet).
- Sessions + State: Persist draft progress, section-by-section completion
  states, and agent feedback loops across long document sessions.
- Callbacks: Stream token-by-token generation and agent handoff indicators.
- Artifacts: Compile final formatted document drafts (Markdown/PDF/DOCX)
  with side-by-side grounded source citations.
- Human-in-the-Loop (HITL): Human must review and sign off on high-liability
  SLA commitments, custom security exceptions, and price models.
- Structured Outputs: Pydantic/JSON schemas for requirement line items,
  compliance status (Compliant / Non-Compliant / Partial), and risk flags.

BACKEND: FastAPI, PostgreSQL (document metadata, requirements register),
ChromaDB/pgvector (vector knowledge store), Redis, background worker for
document shredding and chunking.

FRONTEND: Next.js + TypeScript + Tailwind + shadcn/ui. Two-pane view
(original RFP document viewer on the left, agent drafting panel on the
right), inline citation highlight drawer, compliance risk matrix, and
an interactive approval drawer for flagged commitments.
```

---

# 🧠 PROJECT REQUIREMENTS

Every project should demonstrate real Agentic AI engineering.

Depending on the project, use appropriate capabilities such as:

- Multi-agent architecture
- Agent orchestration
- Tool calling
- MCP where useful
- RAG
- Vector databases
- Long-term / short-term memory
- Structured outputs
- Human-in-the-loop
- Planning
- Reflection / critique
- Agent delegation
- Parallel execution
- Sequential workflows
- Event-driven workflows
- Streaming
- Authentication
- REST APIs
- WebSockets when useful
- Background jobs
- Caching
- Database persistence
- Error handling
- Retry mechanisms
- Observability
- Logging
- Evaluation
- Guardrails
- Rate limiting
- Docker
- CI/CD
- Deployment

Do NOT force every technology into every project.

Use only what genuinely makes architectural sense.

---

# 🏗️ PRODUCTION-GRADE STANDARD

For every project, design it as if it needs to support a real user.

Think about:

### AI Engineering

- Agent boundaries
- Tool boundaries
- Context management
- Token efficiency
- Model selection
- Hallucination reduction
- Evaluation
- Guardrails

### Backend

- API design
- Authentication
- Database
- Async processing
- Error handling
- Logging

### Frontend

The frontend should NOT look like a basic ChatGPT clone.

Create a **modern AI product experience** with things such as:

- Agent activity
- Streaming responses
- Tool execution visibility
- Workflow progress
- Sources/citations
- Agent reasoning STATUS, but never expose hidden chain-of-thought
- Tasks/jobs
- History
- Dashboard
- Results
- Human approval when required

The UI should make the multi-agent system **visually understandable**.

---

# 🎨 FRONTEND EXPERIENCE

I want the frontend to feel like a modern AI product.

Possible stack:

- Next.js
- React
- TypeScript
- Tailwind CSS
- shadcn/ui
- WebSockets / SSE
- Framer Motion when useful

But choose the stack based on the project.

The frontend should communicate:

**"This is an AI system, not just a Python script."**

---

# 🤖 FRAMEWORK-SPECIFIC REQUIREMENTS

## Google ADK Projects

Use Google ADK properly.

Explore appropriate concepts such as:

- Agents
- LLM agents
- Workflow agents
- Sequential agents
- Parallel agents
- Loop agents
- Tools
- Sessions
- State
- Callbacks
- Artifacts
- Evaluation
- Streaming
- Multi-agent orchestration
- Gemini integration
- MCP where useful

Do not use ADK merely as a wrapper around an LLM.

The architecture should clearly demonstrate why ADK is useful.

---

# 🛠️ DEVELOPMENT PROCESS

Build the project in phases.

## Phase 1 — Project Setup

Give me:

- Folder structure
- Python environment
- Node environment
- requirements.txt / pyproject.toml
- package.json
- .env.example
- configuration strategy

---

## Phase 2 — Core Agent System

Build:

- Agents
- Agent roles
- Tools
- Orchestration
- State
- Memory
- Structured outputs

---

## Phase 3 — Knowledge / Data Layer

If required:

- Document ingestion
- Chunking
- Embeddings
- Vector database
- Retrieval
- Reranking
- Metadata
- Citation system

---

## Phase 4 — Backend

Build:

- FastAPI
- API routes
- Services
- Database
- Authentication
- Async jobs
- Streaming
- WebSockets/SSE where appropriate

---

## Phase 5 — Frontend

Build a polished production-style UI.

Include:

- Dashboard
- AI workspace
- Agent activity
- Streaming
- Tool execution
- Results
- Sources
- History
- Settings
- Error states
- Loading states

---

## Phase 6 — Observability

Add:

- Structured logging
- Agent traces
- Tool traces
- Latency
- Token usage
- Errors
- Evaluation metrics

Never expose private chain-of-thought.

Show only safe execution information such as:

```text
Research Agent → searching documents
Data Agent → querying database
Critic Agent → validating result
Final Agent → generating response
```

---

## Phase 7 — Evaluation

Create a proper evaluation system.

Include:

- Test datasets
- Agent tests
- Tool tests
- RAG evaluation
- Response quality
- Hallucination checks
- Latency
- Cost
- Regression tests

---

## Phase 8 — Security

Consider:

- Authentication
- Authorization
- Input validation
- Prompt injection
- Tool abuse
- Secrets management
- Rate limiting
- File validation
- Sandboxing if code execution exists

---

## Phase 9 — Production

Add:

- Docker
- Docker Compose
- Environment configuration
- Production configuration
- Health checks
- CI/CD
- Deployment architecture

---

# ⚠️ IMPORTANT RULES

1. **Do not dump the entire codebase at once. Do it in steps of each phase**
2. Give me a Code and i Will copy paste it.
3. Prefer production-quality architecture over unnecessary complexity.
4. Do not add technologies just to make the project look impressive.
5. The frontend must be treated as a Last part of the project.
