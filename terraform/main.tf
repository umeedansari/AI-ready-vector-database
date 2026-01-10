provider "github" {
  token = var.github_token
}

resource "github_repository" "vector_database" {
  name        = "AI-ready-vector-database"
  description = "AI ready vector database"
  visibility  = "public"

  template {
    owner      = "github"
    repository = "terraform-template-module"
  }
}

