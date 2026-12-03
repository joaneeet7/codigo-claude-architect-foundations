variable "entorno" {
  type = string
}

variable "region" {
  type    = string
  default = "eu-west-1"
}

provider "aws" {
  region = var.region
}

resource "aws_s3_bucket" "imagenes_productos" {
  bucket = "lumbre-imagenes-${var.entorno}"
  tags = {
    entorno = var.entorno
  }
}
