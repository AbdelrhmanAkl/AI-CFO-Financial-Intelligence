# AI CFO — Financial Decision Intelligence System

A multi-agent platform that turns transaction data into financial analysis, risk indicators, forecasts and validated management reports.

**Live demo:** https://ai-cfo-financial-intelligence.streamlit.app/  
**Repository:** https://github.com/AbdelrhmanAkl/AI-CFO-Financial-Intelligence

## Contents

- [Overview](#overview)
- [Capabilities](#capabilities)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Dataset](#dataset)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Deployment](#deployment)
- [Limitations](#limitations)
- [Roadmap](#roadmap)

---

## Overview

AI CFO splits financial analysis across specialized agents orchestrated with **LangGraph**, instead of relying on a single large prompt. Core metrics are computed from database queries, the LLM handles interpretation and reporting, and a final validation step checks the report against the agents’ outputs.

## Capabilities

| Capability | Description |
|---|---|
| **Financial performance** | Answers financial questions by generating SQL over the transaction database |
| **Risk analysis** | Flags high-value transactions and high-frequency accounts using predefined thresholds |
| **Forecasting** | Backtests several models on transaction volume and selects the lowest MAE |
| **AI insights** | Converts analytical results into concise business observations |
| **Executive reports** | Builds a structured management report with suggested actions |
| **Report validation** | Checks numbers, sections, consistency and completeness |

## Architecture

Each request moves through a structured LangGraph workflow:

| Stage | Component | Output |
|:---:|---|---|
| 1 | Supervisor | Routing decision based on the user query |
| 2 | SQL, Risk and Forecast agents | Metrics, risk indicators and volume forecast |
| 3 | Insight Agent | Business observations |
| 4 | Report Agent | Structured management report |
| 5 | Report Validator | Validated report |

### Design Principles

- **Separation of responsibilities:** each agent owns one analytical task.
- **Deterministic calculations:** core metrics come from database operations, not from the LLM.
- **Controlled SQL:** generated queries are validated and limited to analytical operations.
- **Evidence-based model selection:** forecasting models are compared through historical backtesting.
- **Automated validation:** reports are checked against agent outputs.

### Agents

| Agent | Responsibility |
|---|---|
| **Supervisor** | Interprets the request and routes it to the required agents |
| **SQL** | Generates and validates SQL, restricted to analytical queries |
| **Risk** | Analyzes transaction and account-level patterns |
| **Forecast** | Compares Simple Exponential Smoothing, 7-Day Moving Average and Naive Last-Value |
| **Insight** | Summarizes findings for management |
| **Report** | Assembles the outputs of the analytical agents |
| **Validator** | Marks a report **PASSED** only when all checks succeed |

The report covers: Executive Summary, Financial Performance, Risk & Anomaly Analysis, Forecast, Forecast Validation, Historical Observations, AI-Generated Insights, Management Actions, and Data & Methodology.

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python |
| Agents | LangGraph, LangChain |
| LLM (local) | Ollama with Qwen3 8B |
| LLM (cloud) | Google Gemini |
| Data | SQLite, Pandas |
| Evaluation | Scikit-learn |
| Interface | Streamlit |

## Dataset

Each record holds a timestamp, sending and receiving banks and accounts, amounts paid and received with their currencies, payment format and a laundering label.

The public demo uses a dedicated deployment database, a selected subset that is **not statistically equivalent** to the full source data.

| Metric (deployment dataset) | Value |
|---|---:|
| Transactions | 1,085,316 |
| Laundering-tagged transactions | 5,177 |
| High-value transactions | 192,079 |
| High-value, laundering-tagged | 1,010 |
| High-frequency accounts | 4,919 |

## Quick Start

```bash
git clone https://github.com/AbdelrhmanAkl/AI-CFO-Financial-Intelligence.git
cd AI-CFO-Financial-Intelligence

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Configure the LLM provider in `.env`:

```env
# Local (Ollama)
LLM_PROVIDER=ollama
DATABASE_NAME=financial.db
```

```env
# Cloud (Gemini)
LLM_PROVIDER=gemini
GOOGLE_API_KEY=your_api_key
```

Run the app:

```bash
streamlit run app.py
```

## Project Structure

```text
AI-CFO-Financial-Intelligence/
├── agents/
│   ├── forecast_agent.py
│   ├── insight_agent.py
│   ├── local_llm.py
│   ├── report_agent.py
│   ├── report_validator.py
│   ├── risk_agent.py
│   └── sql_agent.py
├── tools/
│   └── database.py
├── workflows/
│   ├── graph.py
│   └── state.py
├── data/
│   └── financial_deployment.db.gz
├── reports/
├── app.py
├── requirements.txt
└── README.md
```

## Deployment

Hosted on **Streamlit Community Cloud** from GitHub, using Google Gemini and a compressed SQLite database that is extracted automatically when needed.

## Limitations

This is an analytics **prototype**, not a production financial or compliance system.

- The public demo runs on a subset of the data.
- Forecasts rely on a limited historical period and are not guarantees.
- Risk indicators are signals for review and **do not establish fraud or financial crime**.
- Insights and recommendations require human review.

## Roadmap

- [ ] Real-time transaction ingestion
- [ ] Advanced anomaly detection and explainable risk scoring
- [ ] Prophet / LSTM forecasting models
- [ ] Interactive transaction investigation and persistent analytical memory
- [ ] Additional KPIs and scheduled reports
- [ ] Role-based access control and human-in-the-loop approvals
- [ ] Production database integration

## Author

**Abdelrahman Akl** — AI Engineer
Agentic AI · LLMs · RAG · Multi-Agent Systems · NLP · Computer Vision

[GitHub](https://github.com/AbdelrhmanAkl) · [LinkedIn](https://www.linkedin.com/in/abdelrahmanakl/)

## License

Licensed under the [Apache License 2.0](LICENSE).

## Disclaimer

An educational and portfolio project. Its outputs are informational and are not financial, investment, legal, accounting or compliance advice.
