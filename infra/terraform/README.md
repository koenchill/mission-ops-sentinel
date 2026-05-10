# MissionOps Sentinel Terraform

This folder contains Terraform infrastructure code for Azure deployment readiness.

The Terraform code is designed to support the MissionOps Sentinel application architecture. It prepares the Azure infrastructure path for CI/CD, security controls, observability, FinOps monitoring, and ATO evidence support.

This Terraform code is not deployed by default. It does not include secrets, live credentials, or tenant specific values.

## Purpose

The Terraform layer supports a future Azure deployment of MissionOps Sentinel by defining the target infrastructure pattern.

It aligns to the application file structure, agent architecture, FinOps workflow, RAG pipeline, and evidence generation model.

## Target Azure Services

The planned Azure services include:

- Azure Resource Group
- Azure Virtual Network and subnets
- Azure Kubernetes Service
- Azure Container Registry
- Azure Key Vault
- Azure Storage Account
- Azure Log Analytics Workspace
- Azure Monitor
- Application Insights
- Azure AI Search
- Azure OpenAI placeholder
- Azure Budgets
- Azure Policy assignments

The goal is to prepare the Azure infrastructure path for MissionOps Sentinel without deploying live cloud resources by default.

No secrets, tenant specific values, or live credentials should be committed to this repository.

## Purpose

This Terraform layer supports future deployment of MissionOps Sentinel to Azure.

It is designed to support:

- Azure infrastructure planning
- CI/CD validation
- Security control alignment
- FinOps monitoring
- Observability
- ATO evidence readiness

## Environment Structure

Each environment folder should contain:

```text
backend.tf
providers.tf
main.tf
variables.tf
outputs.tf
terraform.tfvars.example
```

## Current environments:

environments/dev
environments/prod

Do not commit real terraform.tfvars files.

## Security Rules

Do not commit:

terraform.tfvars
*.tfstate
*.tfstate.*
.terraform/
*.tfplan
*.pem
*.key
*.pfx
.env

## All secrets must come from one of these sources:

GitHub Actions secrets
Azure Key Vault
Environment variables
Secure CI/CD variable groups
Required Tags

## All Azure resources should include these tags:

app                  = missionops-sentinel
environment          = dev | test | staging | prod
owner                = <team or person>
cost_center          = <client defined>
data_classification  = controlled | internal | public
ato_boundary         = missionops-sentinel
deployment_id        = <release version>

## Folder Structure

```text
infra/
└── terraform/
    ├── environments/
    │   ├── dev/
    │   └── prod/
    └── modules/
        ├── resource_group/
        ├── network/
        ├── acr/
        ├── key_vault/
        ├── storage/
        ├── monitor/
        ├── aks/
        ├── ai_search/
        ├── azure_openai/
        ├── budgets/
        └── policy/

Deployment Readiness Workflow

Recommended local validation when Azure backend and variables are ready:

terraform fmt -recursive
terraform init
terraform validate
terraform plan -var-file="terraform.tfvars"

For this portfolio project, use:

terraform fmt -recursive
terraform validate

Only run terraform plan when an Azure subscription, backend, and variables are ready.

CI/CD Plan

The GitHub Actions workflow should run:

terraform fmt -check
terraform init -backend=false
terraform validate

The workflow should not deploy infrastructure by default.

Deployment should require manual approval and protected GitHub environments.

ATO Alignment
Area	Purpose
CM-2	Baseline infrastructure configuration
CM-8	Resource inventory and tagging
AC-2	Identity and access planning
AC-6	Least privilege access
AU-2	Audit event planning
AU-6	Audit review support
CA-7	Continuous monitoring support
SI-4	Monitoring and anomaly detection support
RA-3	Risk assessment support
IR-4	Incident response evidence support
Status

Current status:

Terraform scaffold planned.
No live Azure deployment.
No secrets committed.
Ready for module buildout.

Now create Terraform’s own .gitignore:

```powershell
code .\infra\terraform\.gitignore

Paste this into infra\terraform.gitignore:

# Terraform state files
*.tfstate
*.tfstate.*

# Terraform local working directory
.terraform/

# Terraform plan files
*.tfplan

# Terraform crash logs
crash.log
crash.*.log

# Local variable files
terraform.tfvars
terraform.tfvars.json
*.auto.tfvars
*.auto.tfvars.json

# Keep examples safe to commit
!terraform.tfvars.example

# Override files
override.tf
override.tf.json
*_override.tf
*_override.tf.json

# Secrets and certificates
*.pem
*.key
*.pfx
*.p12
*.crt
*.cer

# Environment files
.env
.env.*

# Local editor files
.vscode/
.idea/
