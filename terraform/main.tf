terraform {
  required_version = ">= 1.5.0"

  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 4.0"
    }
  }
}

provider "docker" {}

data "docker_image" "pokemon" {
  name = var.image_name
}

resource "docker_container" "pokemon" {
  count = var.instance_count

  name    = "pokemon-terraform-${count.index + 1}"
  image   = data.docker_image.pokemon.id
  restart = "unless-stopped"

  ports {
    internal = 8000
    external = var.base_port + count.index
    ip       = "127.0.0.1"
  }
}
