/*
  MissionOps Sentinel, Dev Main

  This file defines the first deployment readiness layer.

  Current scope:
  1. Standard required tags
  2. Resource group placeholder
  3. Naming foundation

  Later steps will move resources into reusable modules.
*/

locals {
  /*
    Required tags support FinOps, inventory, ATO boundary tracking,
    ownership, and deployment traceability.
  */
  required_tags = {
    app                 = "missionops-sentinel"
    environment         = var.environment
    owner               = var.owner
    cost_center         = var.cost_center
    data_classification = var.data_classification
    ato_boundary        = "missionops-sentinel"
    deployment_id       = var.deployment_id
  }

  /*
    Azure resource names should be short, clear, and environment aware.
  */
  resource_group_name = "rg-${var.resource_prefix}-${var.environment}"
}

resource "azurerm_resource_group" "missionops" {
  name     = local.resource_group_name
  location = var.location
  tags     = local.required_tags
}