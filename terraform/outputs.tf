output "application_urls" {
  description = "URLs of deployed Pokemon API instances"
  value = [
    for i in range(var.instance_count) :
    "http://localhost:${var.base_port + i}"
  ]
}

output "container_names" {
  description = "Names of Terraform-managed containers"
  value       = docker_container.pokemon[*].name
}

output "instance_count" {
  description = "Number of deployed application containers"
  value       = length(docker_container.pokemon)
}
