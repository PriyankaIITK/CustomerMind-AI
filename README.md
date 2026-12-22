<div align="center">

# 🧠 CustomerMind AI

### Multi-Agent Customer Intelligence Copilot

**Transform customer data into actionable business insights through natural-language conversations.**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-1C3C3C?style=for-the-badge)](https://langchain-ai.github.io/langgraph/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-pgvector-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org)

[![Groq](https://img.shields.io/badge/Groq-GPT_OSS-F58025?style=for-the-badge)](https://groq.com)
[![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge)](https://ai.google.dev/)
[![React](https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

</div>

---

## Overview

**CustomerMind AI** is an agentic customer intelligence platform designed for B2B companies to analyze customer health, identify churn risks, and generate actionable business recommendations.

Instead of manually navigating CRM dashboards, support ticketing systems, billing records, and spreadsheets, customer success teams can interact with their customer data using natural language.

> "What is the churn risk for Radiant Financial?"

> "Which customers are experiencing SSO login failures?"

> "Draft a follow-up email for the top three at-risk accounts."

The platform combines multi-agent orchestration, structured database retrieval, semantic search, and human-in-the-loop decision-making to deliver evidence-backed customer intelligence.

---

## Key Features

| Feature | Description |
|---|---|
| **Multi-Agent Orchestration** | Seven specialized agents collaborate through a stateful LangGraph workflow. |
| **Hybrid Retrieval** | Combines structured SQL queries with semantic vector search using pgvector. |
| **Fuzzy Entity Resolution** | Resolves approximate customer names using RapidFuzz. |
| **Customer Health Scoring** | Evaluates customer health using support tickets, product usage, billing, and renewal information. |
| **Self-Correcting Pipeline** | A Critic Agent evaluates findings and can trigger replanning or additional retrieval. |
| **Human-in-the-Loop** | Requires human approval before executing proposed actions. |
| **Persistent Memory** | Maintains conversation state using PostgreSQL-based LangGraph checkpoints. |
| **Streaming Responses** | Displays agent execution progress and responses through an interactive chat interface. |
| **User Authentication** | Supports JWT-based authentication and password hashing. |
| **Docker Containerization** | Packages the backend and its dependencies into a reproducible Docker environment. |
| **Logging and Monitoring** | Records agent execution, tool calls, and application activity. |

---

## System Architecture

```mermaid
flowchart TD
    U[User] --> F[React + Vite Frontend]
    F --> API[FastAPI Backend]
    API --> O[LangGraph Orchestrator]

    O --> R[Customer Data Retriever]

    R --> SQL[Structured SQL Retrieval]
    R --> SEM[Semantic Retrieval]

    SQL --> DB[(PostgreSQL)]
    SEM --> VDB[(pgvector)]

    SQL --> A[Analyst]
    SEM --> A

    A --> AP[Action Planner]
    A --> C[Critic]

    AP --> C

    C -->|Additional Information| O
    C -->|Action Approval| HITL[Human-in-the-Loop]
    C -->|Approved Report| REP[Report Generator]

    HITL --> REP
    REP --> F
```

---

## Agent Pipeline

CustomerMind AI uses LangGraph to coordinate specialized agents through a dynamic, directed workflow.

<div align="center">

![Agent Workflow](graph.png)

*LangGraph multi-agent execution workflow*

</div>

### Agent Responsibilities

| Agent | Responsibility | Model / Technology |
|---|---|---|
| Planner | Interprets queries and determines execution paths. | GPT-OSS 120B |
| Customer Data Retriever | Selects tools and retrieves structured customer information. | GPT-OSS 20B |
| Semantic Retriever | Finds relevant ticket information through vector similarity search. | pgvector |
| Analyst | Synthesizes evidence into findings and customer health assessments. | GPT-OSS 120B |
| Action Planner | Recommends concrete business actions. | Gemini |
| Critic | Reviews findings and evaluates action validity. | Gemini |
| Report Generator | Generates structured, user-friendly reports. | GPT-OSS 20B |

The planner dynamically determines which agents are required for each query, avoiding unnecessary execution paths where possible.

---

## Performance & Evaluation

The project includes a short-circuit evaluation framework to evaluate agent routing and tool selection independently of database latency.

| Evaluation Metric | Original Baseline |
|---|---:|
| Agentic Routing Accuracy | 86.7% |
| Autonomous Tool Selection Accuracy | 73.3% |

These results are from the original project evaluation and have not been re-benchmarked for the Dockerized configuration.

---

## Tech Stack

### AI & Agentic Framework

- **LangGraph:** Stateful multi-agent orchestration and checkpoint memory.
- **LangChain:** LLM integration, tool binding, and structured output parsing.
- **Groq:** GPT-OSS models for reasoning, retrieval, and report generation.
- **Google Gemini:** Agent reasoning and action planning.
- **Gemini Embedding 2:** 1536-dimensional embeddings for semantic search.

### Backend & Database

- **FastAPI:** Asynchronous REST APIs and streaming responses.
- **PostgreSQL:** Relational database for customer intelligence.
- **pgvector:** Vector storage and semantic similarity search.
- **SQLAlchemy:** ORM and database connection management.
- **Psycopg:** PostgreSQL connectivity.
- **RapidFuzz:** Fuzzy customer entity resolution.
- **JWT & pwdlib:** Authentication and password security.

### Frontend

- **React**
- **Vite**
- **React Router**
- **React Markdown**
- **Lucide React**

### Deployment & Infrastructure

- **Docker:** Backend containerization and reproducible environments.
- **uv:** Python dependency and package management.

---

## Project Structure

```text
CustomerMind-AI/
│
├── agentic/
│   ├── agents/
│   ├── utils/
│   ├── graph.py
│   └── tools.py
│
├── backend/
│   ├── services/
│   ├── user/
│   ├── utils/
│   └── main.py
│
├── rag/
│   ├── data_prep/
│   ├── retrievers/
│   ├── vector_store/
│   └── save_emb_pipeline.py
│
├── db_scripts/
│   ├── db_connect.py
│   ├── tables.py
│   └── data_insert.py
│
├── configs/
├── logger/
├── tests/
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .project-root
├── graph.png
├── langgraph.json
├── pyproject.toml
├── uv.lock
├── LICENSE
└── README.md
```

---

## Database Schema

The database organizes customer intelligence across interconnected relational tables.

| Table | Description |
|---|---|
| `accounts` | Company profiles, contract values, plans, and renewal details. |
| `contacts` | Customer contacts and decision-maker information. |
| `tickets` | Support tickets, priorities, descriptions, and vector embeddings. |
| `ticket_messages` | Conversations associated with support tickets. |
| `usage_events` | Customer product usage activity. |
| `subscriptions` | Subscription plans and contract details. |
| `invoices` | Invoice amounts, payment status, and due dates. |
| `billing_events` | Payment and billing-related activity. |
| `emails` | Customer email communication. |
| `meetings` | Historical customer meetings. |
| `call_transcripts` | Customer call transcripts. |
| `csm_notes` | Customer success manager observations. |
| `feedback` | Feedback on recommendations. |
| `outcomes` | Outcomes associated with customer actions. |

---

## Getting Started

### Prerequisites

- Python 3.12+
- Node.js and npm
- PostgreSQL with pgvector
- uv package manager
- Docker Desktop
- Groq API key
- Google Gemini API key

### Environment Configuration

Create a `.env` file in the project root:

```dotenv
DATABASE_URL=your_postgresql_connection_string
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
SECRET_KEY=your_jwt_secret
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
ENABLE_EMAIL_DELIVERY=false
```

**Never commit your `.env` file or API keys to GitHub.**

### Database Initialization

Enable pgvector in the target PostgreSQL database.

Install the Python dependencies:

```bash
uv sync
```

Create the database tables:

```bash
uv run python -m db_scripts.tables
```

When a compatible customer dataset is available, initialize a fresh database using:

```bash
uv run python -m db_scripts.data_insert
uv run python -m rag.save_emb_pipeline
```

Initialize the LangGraph PostgreSQL checkpoint schema before starting conversations.

### Running Locally

Start the FastAPI backend:

```bash
uv run uvicorn backend.main:app --reload
```

Start the frontend in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

| Service | Local URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

---

## Docker Deployment

The FastAPI backend is containerized using Docker to ensure consistent application execution across different environments.

### Build the Docker Image

```bash
docker build -t customermind-backend .
```

### Run the Docker Container

```bash
docker run --rm --env-file .env -p 127.0.0.1:8000:8000 customermind-backend
```

### Docker Architecture

```text
GitHub Source Code
        |
        v
   Docker Image
        |
        v
  FastAPI Container
        |
        +--> PostgreSQL + pgvector
        |
        +--> Groq & Gemini APIs
```

The Docker configuration uses `uv.lock` for dependency management and keeps sensitive environment variables outside the image.

---

## Usage Examples

### Customer Intelligence

> What is the customer health status of Radiant Financial?

### Churn Risk Analysis

> Which five customers have the highest churn risk?

### Semantic Search

> Find customers experiencing authentication or SSO issues.

### Business Recommendations

> Recommend actions to improve retention for at-risk customers.

### Conversation Memory

> Tell me about Radiant Financial.

Followed by:

> What are its major support issues?

---

## Roadmap

- [x] Multi-Agent Orchestration
- [x] Hybrid SQL and Semantic Retrieval
- [x] Agent Evaluation Framework
- [x] Persistent Conversation Memory
- [x] React Frontend
- [x] JWT Authentication
- [x] Human-in-the-Loop Approval
- [x] Docker Containerization
- [ ] Cloud Deployment
- [ ] Advanced Observability
- [ ] Performance Optimization

---

## License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">



Built with LangGraph, FastAPI, PostgreSQL, React and Docker.

</div>