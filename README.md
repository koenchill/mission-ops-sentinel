# MissionOps Sentinel

MissionOps Sentinel is an Azure aligned multi-agent AI platform for security risk monitoring, FinOps analysis, root cause analysis, RAG evaluation, and ATO evidence generation.

The project shows how agentic AI workflows can support secure cloud operations in a federal style environment where traceability, structured outputs, audit evidence, and cost awareness matter.

## Project Purpose

MissionOps Sentinel was built as a portfolio project aligned to Agentic AI Engineer work involving Azure, multi-agent orchestration, model evaluation, cloud cost monitoring, and secure AI workflow design.

The platform connects security risk and cloud spend in one workflow. It ingests events, classifies risk, maps findings to security frameworks, analyzes behavior, reviews cloud spend, detects anomalies, performs root cause analysis, and generates evidence artifacts for audit review.

The goal is to demonstrate a practical agentic AI system that is:

- Modular
- Testable
- Audit ready
- Azure aligned
- Built with structured outputs
- Designed for human review and oversight
- Mapped to NIST 800-53 Rev. 5 control areas

## Architecture

The architecture shows how users, CI/CD, agent services, FinOps modules, RAG services, Azure managed services, observability, and evidence outputs work together.

![MissionOps Sentinel Azure Architecture](docs/architecture/missionops_sentinel_azure_architecture.png)

The main architecture includes:

- GitHub Actions for CI/CD checks
- Azure Kubernetes Service as the target runtime
- MCP registry for agent tool routing
- LangGraph style orchestration for workflow control
- Azure OpenAI for model based reasoning
- Azure AI Search for RAG retrieval
- Azure Blob Storage for evidence and evaluation artifacts
- Azure Monitor, Application Insights, and Log Analytics for observability
- Azure Cost Management, Budgets, Advisor, and Policy for FinOps governance
- Microsoft Entra ID and Key Vault for identity and secret management

## What This Repo Includes

- 11 agent modules aligned to the project plan
- MCP style registry for loose tool communication
- Pydantic schemas for structured outputs
- Guardrail and context budget decorators
- FinOps ETL, anomaly detection, RCA, tagging, token tracking, forecasting, and dashboard payloads
- RAG chunking, retrieval, embedding stub, and evaluation baseline
- Evidence folders for ATO review artifacts
- Azure Workbook JSON starter files
- GitHub Actions workflows for cost policy checks and RAG evaluation
- Pytest coverage for the core portfolio logic

## Agent Roster

MissionOps Sentinel uses 11 agents.

| Agent | Purpose |
|---|---|
| Intake Agent | Accepts raw events, normalizes inputs, and creates case context |
| Retrieval Agent | Supports evidence search and RAG lookup |
| Triage Agent | Classifies priority, severity, and confidence |
| Framework Mapping Agent | Maps findings to NIST 800-53 and MITRE ATT&CK |
| Threat Modeling Agent | Reviews attack paths and threat surface |
| Incident Response Agent | Recommends response playbook actions |
| Behavior Analytics Agent | Scores anomalies and supports security RCA |
| Predictive Risk Agent | Produces risk forecasts and spend risk signals |
| FinOps Agent | Runs cost analysis, anomaly detection, and spend RCA workflows |
| Evidence and Reporting Agent | Packages evidence and generates reports |
| Human Review Agent | Captures review decisions, escalations, and dispositions |

## MCP Tool Registry

MCP is used as the agent communication pattern. Agents do not call each other directly. Tool calls move work through the workflow.

| MCP Tool | Owner Agent | Purpose |
|---|---|---|
| ingest_event | Intake Agent | Normalize raw event input and create case context |
| search_evidence | Retrieval Agent | Search indexed documents, prior cases, and supporting evidence |
| classify_triage | Triage Agent | Assign priority, severity, and confidence |
| map_to_nist | Framework Mapping Agent | Map a finding to NIST 800-53 control areas |
| map_to_mitre | Framework Mapping Agent | Map a finding to MITRE ATT&CK techniques |
| model_threat | Threat Modeling Agent | Produce threat model context and attack path analysis |
| execute_playbook | Incident Response Agent | Recommend incident response playbook actions |
| get_behavior_score | Behavior Analytics Agent | Return anomaly score and security RCA context |
| get_risk_forecast | Predictive Risk Agent | Return forecasted risk score and spend risk signal |
| get_finops_summary | FinOps Agent | Return spend summary, anomalies, and FinOps findings |
| package_evidence | Evidence and Reporting Agent | Bundle artifacts for ATO style review |
| generate_report | Evidence and Reporting Agent | Produce executive or audit focused reporting |
| submit_review | Human Review Agent | Submit finding for human review |
| close_review | Human Review Agent | Record final disposition |

## FinOps and RCA Workflow

The FinOps workflow reviews cloud cost and operational signals, then creates evidence artifacts for audit review.

Core workflow:

1. Collect cost data from sample Azure cost export files.
2. Normalize cost records and calculate forecasted spend.
3. Check budget thresholds.
4. Detect anomalies with Isolation Forest and rolling z-score logic.
5. Track token usage and cost per case.
6. Validate required resource tags.
7. Generate spend RCA and security RCA outputs.
8. Package evidence for review.

## Key Control Themes
NIST SP 800-53 Rev. 5 Moderate evidence tracking
Audit logging with SHA-256 hashes only
Least privilege service design
Structured LLM output validation
Prompt injection and insecure output handling controls
FinOps monitoring, anomaly detection, and RCA
Human review fallback for low confidence results

## Expected evidence locations:

```text
evidence/finops/
evidence/rca/
evidence/eval/
```

## How to Run Locally

## This project was tested using Windows, VS Code, and PowerShell.
## PowerShell Setup

Create and activate the virtual environment:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

## Install dependencies:

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

## Run tests:

python -m pytest

Run the demo pipeline:

python scripts\run_demo.py

## Check Git status:

git status
Bash Setup
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest
Test Result

## Current validation status:

The test suite validates the core agent and FinOps modules, including:

Framework mapping agent
Budget threshold logic
Cost anomaly detection
Cost collection
Cost per case calculation
Security RCA
Spend RCA
Token cost tracking
Demo Command

## Run the demo pipeline with:

python scripts\run_demo.py

The demo generates sample outputs under the evidence folder and prints an executive style report.

## Azure Deployment Status

This repo is Azure ready by design.

It does not deploy live Azure infrastructure. The files, configs, KQL workbook starters, controls mapping, evidence outputs, and workflow checks are prepared for later deployment review.

## Target Azure services include:

Azure Kubernetes Service
Azure OpenAI
Azure AI Search
Azure Blob Storage
Azure Monitor
Application Insights
Log Analytics Workspace
Azure Cost Management
Azure Budgets
Azure Advisor
Azure Policy
Azure Key Vault
Microsoft Entra ID
Repository Structure
config/
app/
docs/
observability/
evidence/
tests/
.github/
Repository Description


| Capability                   | Control Alignment      | Evidence Output              |
| ---------------------------- | ---------------------- | ---------------------------- |
| Cost monitoring              | CA-7, SI-4             | monthly_cost_report.json     |
| Budget alerts                | CA-7, AU-6             | budget_alerts.json           |
| Resource tagging             | CM-8, CM-2             | tag_compliance_report.json   |
| Cost anomaly detection       | SI-4, AU-6, RA-3       | cost_anomaly_report.json     |
| Advisor recommendations      | CM-8, RA-5             | advisor_recommendations.json |
| Token and activity tracking  | AU-2, AU-3, AU-6       | token_usage_report.json      |
| Cost per case tracking       | PM, CA                 | cost_per_case_report.json    |
| Spend RCA                    | IR-4, SI-4, AU-6       | spend_rca_report.json        |
| Security RCA                 | IR-4, IR-5, SI-4, RA-3 | security_rca_report.json     |
| Structured output validation | SI-10, SI-15           | schema validation status     |
| RAG evaluation               | CA-7, SA-11            | rag_quality_report.json      |
| Continuous evaluation        | CA-7, CA-2             | evidence/eval artifacts      |

## Production-style Azure multi-agent AI platform for security risk, FinOps monitoring, RCA, RAG evaluation, and ATO evidence generation.

Recommended GitHub Topics
agentic-ai
langgraph
mcp
azure
finops
nist-800-53
security-automation
rag
ai-governance
cloud-security

After saving README.md, run:

```powershell
git add README.md
git commit -m "Organize README portfolio content"
git push