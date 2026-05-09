# Cloud Spend Monitoring Plan

MissionOps Sentinel tracks Azure cost, model token usage, agent activity, and case volume in one evidence path.

## Data sources

- Microsoft Cost Management export CSV
- Azure Budgets threshold status
- Azure Advisor idle resource recommendations
- Application Insights agent audit entries
- Case and human review logs

## ATO evidence

- evidence/finops/monthly_cost_report.json
- evidence/finops/budget_alerts.json
- evidence/finops/token_usage_report.json
- evidence/finops/cost_per_case_report.json
