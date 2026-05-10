# MissionOps Sentinel

MissionOps Sentinel is a portfolio grade multi agent AI security and FinOps platform. It shows how security risk, cloud spend, audit evidence, and human review fit into one Azure ready workflow.

## What this repo includes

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

## Local setup, PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest
```

## Local setup, Bash

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest
```

## Demo run

```powershell
python scripts\run_demo.py
```

The demo writes fresh evidence files under `evidence/` and prints an executive report.

## Azure deployment status

This repo is Azure ready by design. It does not deploy live Azure infrastructure. The files, configs, KQL workbook starters, controls mapping, evidence outputs, and workflow checks are prepared so the project is ready for later deployment review.

## Key control themes

- NIST SP 800-53 Rev. 5 Moderate evidence tracking
- Audit logging with SHA-256 hashes only
- Least privilege service design
- Structured LLM output validation
- Prompt injection and insecure output handling controls
- FinOps monitoring, anomaly detection, and RCA
- Human review fallback for low confidence results

## Architecture

![MissionOps Sentinel Azure Architecture](docs/architecture/missionops_sentinel_azure_architecture.png)

## Confirm the README looks right on GitHub

- Project overview
- Architecture diagram
- Run commands
- Test status, 10 passed
- Agent roster
- FinOps and RCA workflow
- NIST 800-53 alignment

## Repo description

Production-style Azure multi-agent AI platform for security risk, FinOps monitoring, RCA, RAG evaluation, and ATO evidence generation.

## GitHub topics

- agentic-ai
- langgraph
- mcp
- azure
- finops
- nist-800-53
- security-automation
- rag
- ai-governance
- cloud-security