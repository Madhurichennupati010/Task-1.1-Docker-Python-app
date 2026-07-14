# Docker Flask Application

## Project Overview

This project demonstrates how to containerize a simple Python Flask web application using Docker. The application is packaged into a Docker image and executed inside a Docker container. The source code is managed with GitHub, and the Docker image is published to Docker Hub.

---

## Project Structure

```
flask-docker-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

---

## Tech Stack

- Python 3.12
- Flask
- Docker
- Docker Hub
- Git
- GitHub
- Visual Studio Code

---

## Build Docker Image

```bash
docker build -t flask-docker-app:v1 .
```

---

## Run Docker Container

```bash
docker run -d --name flask-container -p 5000:5000 flask-docker-app:v1
```

---

## Verify Running Container

```bash
docker ps
```

---

## Access the Application

```
http://localhost:5000
```

---

## Health Endpoint

```
http://localhost:5000/health
```

---

## Push to Docker Hub

```bash
docker login

docker tag flask-docker-app:v1 your-dockerhub-username/flask-docker-app:v1

docker push your-dockerhub-username/flask-docker-app:v1
```

---

## Push to GitHub

```bash
git init

git add .

git commit -m "Initial Commit"

git branch -M main

git remote add origin https://github.com/yourusername/flask-docker-app.git

git push -u origin main
```

---

## Output

- Flask application running on Docker
- Browser accessible on localhost:5000
- Docker image stored in Docker Hub
- Source code available in GitHub

---

## Author

**Madhuri Chennupati**

DevOps Engineer

Docker | Kubernetes | AWS | CI/CD | GitHub Actions