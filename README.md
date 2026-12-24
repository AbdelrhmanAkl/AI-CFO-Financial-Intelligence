# AI CFO — Financial Decision Intelligence System

**An Agentic AI platform for financial analytics, risk intelligence, forecasting, and automated executive reporting.**

AI CFO transforms large-scale financial transaction data into actionable business intelligence through a coordinated multi-agent architecture powered by **LangGraph, LangChain, and Large Language Models (LLMs)**.

Rather than relying on a single AI prompt, the system distributes analytical responsibilities across specialized agents, combines deterministic financial computations with AI-driven interpretation, and validates generated reports before presenting them.

<p align="center">

  **[Live Demo](https://ai-cfo-financial-intelligence.streamlit.app/) · [GitHub Repository](https://github.com/AbdelrhmanAkl/AI-CFO-Financial-Intelligence)**

</p>

---

## Overview

Financial decision-making requires more than generating summaries from raw data. It requires reliable calculations, risk awareness, historical analysis, and clear reporting.

AI CFO addresses this challenge through an orchestrated workflow that:

- Analyzes financial performance using database-driven SQL queries.
- Identifies potentially suspicious transaction and account patterns.
- Evaluates forecasting models using historical backtesting.
- Generates business insights from analytical evidence.
- Produces structured executive reports.
- Validates report consistency, completeness, and numerical accuracy.

**Core Design Philosophy:** The database is the source of truth for financial calculations. LLMs interpret analytical results rather than inventing financial figures.

## Key Features

| Feature | Description |
|---|---|
| Financial Intelligence | Natural-language financial questions translated into validated SQL queries. |
| Risk Intelligence | Identifies high-value transactions and high-frequency accounts using predefined thresholds. |
| Predictive Analytics | Evaluates multiple forecasting models and selects the best-performing model based on MAE. |
| AI-Powered Insights | Converts analytical findings into concise management-level observations. |
| Executive Reporting | Generates structured financial reports with actionable recommendations. |
| Report Validation | Checks numerical consistency, required sections, completeness, and agent outputs. |
| Multi-Agent Orchestration | Coordinates specialized agents through a structured LangGraph workflow. |

## System Architecture

AI CFO uses a **Supervisor-based Multi-Agent Architecture** orchestrated with LangGraph.

Each agent has a clearly defined responsibility, allowing the system to separate data analysis, interpretation, reporting, and validation.

### Workflow

```mermaid
flowchart TD
    A[User Financial Query] --> B[Supervisor Agent]

    B --> C[SQL Agent]
    B --> D[Risk Agent]
    B --> E[Forecast Agent]

    C --> F[Analytical Results]
    D --> F
    E --> F

    F --> G[Insight Agent]
    G --> H[Executive Report Agent]
    H --> I[Report Validator]

    I --> J{Validation Passed?}
    J -->|Yes| K[Validated Financial Report]
    J -->|No| L[Validation Failure]
```

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Supervisor Agent | Interprets user requests and determines which analytical agents are required. |
| SQL Agent | Generates and validates read-only analytical SQL queries. |
| Risk Agent | Evaluates transaction-level and account-level risk patterns. |
| Forecast Agent | Compares forecasting models and evaluates their predictive performance. |
| Insight Agent | Converts analytical outputs into meaningful business observations. |
| Report Agent | Consolidates agent outputs into a structured executive report. |
| Report Validator | Validates report structure, numerical consistency, and completeness. |

### Executive Report Structure

Generated reports cover:

1. Executive Summary
2. Financial Performance
3. Risk & Anomaly Analysis
4. Financial Forecast
5. Forecast Validation
6. Historical Observations
7. AI-Generated Insights
8. Recommended Management Actions
9. Data & Methodology

## Engineering Principles

**1. Deterministic Financial Computation**

Financial metrics are calculated through database operations rather than delegated to the LLM.

**2. Controlled SQL Execution**

Generated SQL is validated and restricted to analytical operations to reduce unsafe database interactions.

**3. Separation of Responsibilities**

Each agent performs a specialized task, improving workflow organization and maintainability.

**4. Evidence-Based Forecasting**

Forecasting models are evaluated against historical observations using Mean Absolute Error (MAE).

**5. Automated Report Validation**

The final validator checks generated reports against the underlying analytical outputs. A report is marked `PASSED` only when all required checks succeed.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Local LLM | Ollama — Qwen3 8B |
| Cloud LLM | Google Gemini |
| Database | SQLite |
| Data Processing | Pandas |
| Model Evaluation | Scikit-learn |
| Frontend | Streamlit |
| Deployment | Streamlit Community Cloud |

## Forecasting Methodology

The forecasting agent evaluates three baseline models:

- **Simple Exponential Smoothing**
- **7-Day Moving Average**
- **Naive Last-Value Forecast**

Models are compared using historical backtesting, with the lowest Mean Absolute Error (MAE) determining the selected model.

The system focuses on transaction-volume forecasting rather than treating predictions as guaranteed financial outcomes.

## Dataset & Analytical Scale

The system works with financial transaction records containing:

- Transaction timestamps.
- Sending and receiving banks.
- Sending and receiving account identifiers.
- Paid and received amounts.
- Transaction currencies.
- Payment formats.
- Money-laundering labels.

### Public Demo Dataset

The deployed application uses a dedicated SQLite database containing a selected subset of the source dataset.

| Metric | Deployment Value |
|---|---:|
| Total Transactions | 1,085,316 |
| Laundering-Tagged Transactions | 5,177 |
| High-Value Transactions | 192,079 |
| High-Value, Laundering-Tagged Transactions | 1,010 |
| High-Frequency Accounts | 4,919 |

**Important:** These figures describe the deployment dataset and should not be interpreted as statistically equivalent to the full source dataset.

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- Ollama (for local LLM inference), or a Google Gemini API key.

### 1. Clone the Repository

```bash
git clone https://github.com/AbdelrhmanAkl/AI-CFO-Financial-Intelligence.git

cd AI-CFO-Financial-Intelligence
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the LLM Provider

Create a `.env` file in the project root.

**Option A — Local Inference with Ollama**

```env
LLM_PROVIDER=ollama
DATABASE_NAME=financial.db
```

Make sure Ollama is running and the required model is available.

**Option B — Cloud Inference with Gemini**

```env
LLM_PROVIDER=gemini
GOOGLE_API_KEY=your_api_key
```

Keep API keys and other credentials in environment variables. Never commit secrets to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL provided by Streamlit.

## Project Structure

```text
AI-CFO-Financial-Intelligence/
│
├── agents/
│   ├── forecast_agent.py
│   ├── insight_agent.py
│   ├── local_llm.py
│   ├── report_agent.py
│   ├── report_validator.py
│   ├── risk_agent.py
│   └── sql_agent.py
│
├── tools/
│   └── database.py
│
├── workflows/
│   ├── graph.py
│   └── state.py
│
├── data/
│   └── financial_deployment.db.gz
│
├── reports/
│
├── app.py
├── requirements.txt
└── README.md
```

## Deployment

The public application is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

Deployment configuration includes:

- Google Gemini as the cloud LLM provider.
- A compressed SQLite deployment database.
- Automatic database extraction when required.
- Streamlit-based interactive interface.

**[Explore the Live Application](https://ai-cfo-financial-intelligence.streamlit.app/)**

## Limitations & Responsible Use

AI CFO is an educational and portfolio-level analytics prototype, not a production financial, banking, fraud-detection, or regulatory compliance system.

Current limitations include:

- The public demo uses a selected subset of the original dataset.
- Forecasting depends on a limited historical period.
- Risk indicators are predefined analytical signals and do not establish fraud or financial crime.
- AI-generated insights and recommendations require human review.
- The current architecture does not provide a complete production-grade financial governance or compliance framework.

## Roadmap

- [ ] Real-time transaction ingestion.
- [ ] Advanced anomaly detection and explainable risk scoring.
- [ ] Additional forecasting models (Prophet / LSTM).
- [ ] Interactive transaction investigation.
- [ ] Persistent analytical memory.
- [ ] Additional financial KPIs and scheduled reports.
- [ ] Role-Based Access Control (RBAC).
- [ ] Human-in-the-loop approval workflows.
- [ ] Production database integration.

## Author

**Abdelrahman Akl**

AI Engineer | AI & ML Instructor

Specializing in:

Agentic AI · Multi-Agent Systems · LLMs · RAG · NLP · Computer Vision · Deep Learning

- **GitHub:** [AbdelrahmanAkl](https://github.com/AbdelrhmanAkl)
- **LinkedIn:** [Abdelrahman Akl](https://www.linkedin.com/in/abdelrahmanakl/)

## License

This project is licensed under the **Apache License 2.0**. See the [LICENSE](LICENSE) file for details.

---

<p align="center">

**Built to explore how Agentic AI can support more reliable financial decision-making.**

</p>

**Disclaimer:** This project is intended for educational and demonstration purposes only. Its outputs do not constitute financial, investment, legal, accounting, or compliance advice.
