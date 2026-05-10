/*
  MissionOps Sentinel, Dev Variables

  These variables define the dev deployment inputs.

  Do not place real secrets here.
  Use terraform.tfvars.example for safe sample values.
  Use terraform.tfvars locally, but never commit it.
*/

variable "location" {
  description = "Azure region for dev resources."
  type        = string
  default     = "eastus"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "test", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, test, staging, or prod."
  }
}

variable "owner" {
  description = "Resource owner or team name."
  type        = string
}

variable "cost_center" {
  description = "Cost center used for FinOps tracking."
  type        = string
}

variable "data_classification" {
  description = "Data classification label for deployed resources."
  type        = string
  default     = "internal"

  validation {
    condition     = contains(["controlled", "internal", "public"], var.data_classification)
    error_message = "Data classification must be controlled, internal, or public."
  }
}

variable "deployment_id" {
  description = "Deployment or release identifier."
  type        = string
  default     = "dev-local"
}

variable "resource_prefix" {
  description = "Short prefix used for resource names."
  type        = string
  default     = "mos"
}

variable "monthly_budget_amount" {
  description = "Monthly budget threshold for the dev environment."
  type        = number
  default     = 250
}