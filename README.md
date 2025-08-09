# Ansible + Nginx + Python Demo

Project that uses Ansible to deploy a Python application with Nginx as reverse proxy, all running in Docker containers.

## Project Structure

```
ansible-nginx-python-demo/
├── app/                    # Python Flask application
├── ansible/               # Ansible configuration
│   ├── playbooks/
│   ├── roles/nginx/
│   └── inventory/
├── docker-compose.yml     # Container orchestration
└── Makefile              # Basic commands
```

## Requirements

- Docker and Docker Compose
- Python 3.8+ with pip
- Ansible

## Quick Start

```bash
# Install dependencies
make install

# Deploy everything
make deploy

# Test
make test
```

## Available Commands

- `make install` - Install Ansible and dependencies
- `make deploy` - Deploy with Ansible
- `make up` - Docker Compose only
- `make down` - Stop containers
- `make test` - Test the application

## Access

- **Nginx (proxy)**: http://localhost
- **Direct app**: http://localhost:8080
- **Health check**: http://localhost/health

## What Ansible Does

1. Checks if Docker is installed
2. Generates Nginx configuration from templates
3. Copies files to `~/python-hola-mundo` directory
4. Runs `docker compose up`

## Troubleshooting

```bash
# View logs
docker logs python-hola-mundo
docker logs nginx-proxy

# Clean everything
make down
docker system prune -f
```