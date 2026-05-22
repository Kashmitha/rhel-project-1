# Containerized Employee Portal

This project is part of my DevOps internship preparation.

The goal of this project is to understand how a real-world application is built, containerized, and managed using Docker on RHEL 10.

The application contains:

- Frontend service
- Backend API service
- Nginx reverse proxy
- Docker Compose setup
- CI pipeline using GitHub Actions

## Project Architecture

User Request
    ↓
Nginx Reverse Proxy
    ├── Frontend
    └── Backend API

## Tech Stack

- RHEL 10
- Docker
- Docker Compose
- Python Flask
- Nginx
- Git
- GitHub Actions

## Features

- Employee API
- Frontend employee portal
- Multi-container setup
- Reverse proxy architecture
- CI pipeline

## Project Structure

```text
project-1/
├── backend
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend
│   ├── index.html
│   └── Dockerfile
├── nginx
│   └── default.conf
├── docs
├── docker-compose.yml
└── README.md
```

## Run Project

Start application:

```bash
docker compose up -d --build
```

Stop application:

```bash
docker compose down
```

Access application:

```text
http://localhost
```

## Learning Outcome

This project helped me understand:

- Docker containerization
- Multi-container applications
- Reverse proxy setup
- CI pipeline basics
- Git workflow
- DevOps project structure
