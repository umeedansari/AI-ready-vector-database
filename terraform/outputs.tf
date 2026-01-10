output "repo_name" {
  description = "Repository name"
  value       = github_repository.vector_database.name
}

output "repo_full_name" {
  description = "Owner/repo"
  value       = github_repository.vector_database.full_name
}

output "repo_http_url" {
  description = "HTTPS URL"
  value       = github_repository.vector_database.http_clone_url
}

output "repo_ssh_url" {
  description = "SSH URL"
  value       = github_repository.vector_database.ssh_clone_url
}

output "repo_html_url" {
  description = "Web URL"
  value       = github_repository.vector_database.html_url
}