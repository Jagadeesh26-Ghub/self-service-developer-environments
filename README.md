# Self-Service Developer Environments

## Project Overview

This project automates the creation and destruction of temporary
developer testing environments on AWS.

## Technologies

- AWS EC2
- Terraform
- Docker
- Docker Compose
- GitHub Actions
- AWS IAM and OIDC
- PostgreSQL

## Project Objectives

- Create temporary environments for developers.
- Automatically deploy application and database.
- Generate unique environment names and URLs.
- Destroy environments after expiry or Pull Request closure.
- Monitor resource usage and estimated cost.
