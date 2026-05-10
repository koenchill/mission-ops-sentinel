/*
  MissionOps Sentinel, Dev Outputs

  Outputs provide visibility into the planned Azure deployment baseline.
  Do not output secrets.
*/

output "resource_group_name" {
  description = "Name of the MissionOps Sentinel dev resource group."
  value       = azurerm_resource_group.missionops.name
}

output "location" {
  description = "Azure region used for the dev environment."
  value       = azurerm_resource_group.missionops.location
}

output "required_tags" {
  description = "Required tags applied to Azure resources."
  value       = local.required_tags
}