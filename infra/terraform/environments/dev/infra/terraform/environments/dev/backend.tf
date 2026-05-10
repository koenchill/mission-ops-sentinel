/*
  MissionOps Sentinel, Dev Backend

  This backend is intentionally local for portfolio readiness.

  For real Azure deployment, replace this with an Azure Storage remote backend.
  Do not commit backend access keys or storage account secrets.
*/

terraform {
  backend "local" {
    path = "terraform.tfstate"
  }
}