/*
  MissionOps Sentinel, Dev Environment Providers

  This file defines the Terraform and Azure provider requirements.

  Security note:
  Do not place Azure credentials in this file.
  Authentication should come from Azure CLI, GitHub Actions OIDC,
  environment variables, or a secure CI/CD identity.
*/

terraform {
  required_version = ">= 1.6.0"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

provider "azurerm" {
  features {}
}