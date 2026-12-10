variable "image_name" {
  description = "Docker image for the Pokemon API"
  type        = string
  default     = "pokemon-api:1.1.0"
}

variable "instance_count" {
  description = "Number of Pokemon API instances"
  type        = number
  default     = 1

  validation {
    condition = (
      var.instance_count >= 1 &&
      var.instance_count <= 10 &&
      floor(var.instance_count) == var.instance_count
    )
    error_message = "Instance count must be an integer between 1 and 10."
  }
}

variable "base_port" {
  description = "Starting host port for API instances"
  type        = number
  default     = 8001
}
