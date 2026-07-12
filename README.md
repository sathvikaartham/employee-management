# Employee Management System - DevOps Project

A full-stack Employee Management System built and deployed using modern DevOps practices.

The project demonstrates containerization, CI/CD automation, Docker networking, database integration, and Docker image publishing.

---

# Project Architecture

```
Developer
    |
    ↓
Git Repository
    |
    ↓
GitHub Actions CI/CD
    |
    ↓
Docker Hub
    |
    ↓
Docker Compose
    |
 ┌───────────────┐
 │               │
 ↓               ↓

Frontend       Backend
Nginx          Flask
               |
               ↓
             MySQL

```

---

# Tech Stack

## Frontend

- HTML
- CSS
- JavaScript
- Nginx

## Backend

- Python
- Flask
- Flask-CORS
- mysql-connector-python

## Database

- MySQL 8

## DevOps Tools

- Git
- GitHub
- Docker
- Docker Compose
- GitHub Actions
- Docker Hub

---

# Project Structure

```
employee-management/

│
├── backend/
│   ├── app.py
│   ├── routes.py
│   ├── database.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── dashboard.html
│   ├── employees.html
│   ├── leave.html
│   ├── css/
│   ├── js/
│   └── Dockerfile
│
├── employee_management.sql
├── docker-compose.yml
│
└── .github/
    └── workflows/
        └── docker.yml

```

---

# Features

## Authentication

- User login
- Admin authentication
- MySQL-based validation

API:

```
POST /login
```

---

## Employee Management

Features:

- Add employee
- View employees

APIs:

```
POST /employees

GET /employees
```

---

## Leave Management

Features:

- Apply leave
- View leave history

APIs:

```
POST /leave

GET /leave
```

---

# Docker Implementation

The application uses three containers:

## Frontend Container

Technology:

```
Nginx Alpine
```

Purpose:

- Serves HTML, CSS, JavaScript files

Port:

```
8080:80
```

---

## Backend Container

Technology:

```
Python Flask
```

Purpose:

- Provides REST APIs
- Handles business logic
- Communicates with MySQL

Port:

```
5001:5000
```

---

## Database Container

Technology:

```
MySQL 8
```

Purpose:

- Stores employee data
- Handles authentication data

Port:

```
3306:3306
```

---

# Docker Compose

The complete application can be started using:

```bash
docker compose up --build
```

Docker Compose automatically:

- Creates containers
- Creates network
- Connects services
- Starts database and application

---

# Container Communication

Backend connects to MySQL using Docker service name:

```python
host="mysql"
```

Instead of:

```python
host="localhost"
```

Docker Compose creates an internal network where services communicate using service names.

---

# Data Persistence

MySQL data is stored using Docker volumes:

```yaml
volumes:
  - mysql-data:/var/lib/mysql
```

This ensures database data remains available even if containers are recreated.

---

# CI/CD Pipeline

Implemented using GitHub Actions.

Workflow:

```
Git Push

    ↓

GitHub Actions

    ↓

Build Docker Images

    ↓

Login to Docker Hub

    ↓

Push Images

    ↓

Validate Docker Compose

```

---

# Docker Hub Images

Images are automatically published to Docker Hub:

Backend:

```
sathvikaartham/employee-management-backend
```

Frontend:

```
sathvikaartham/employee-management-frontend
```

---

# Running the Application Locally

Clone repository:

```bash
git clone https://github.com/sathvikaartham/employee-management.git
```

Navigate:

```bash
cd employee-management
```

Start application:

```bash
docker compose up --build
```

Application URLs:

Frontend:

```
http://localhost:8080
```

Backend:

```
http://localhost:5001
```

---

# Testing APIs

## Login

```bash
curl -X POST http://localhost:5001/login \
-H "Content-Type: application/json" \
-d '{"email":"sathvika@gmail.com","password":"123456"}'
```

---

# Problems Faced and Solutions

## Frontend Blank Screen

Problem:

Frontend container started but page was empty.

Solution:

- Fixed frontend files
- Rebuilt Docker image

---

## Backend Connection Failure

Problem:

Frontend could not communicate with Flask.

Solution:

- Verified ports
- Fixed backend URL configuration

---

## MySQL Tables Missing

Problem:

```
Table employee_management.users doesn't exist
```

Solution:

Imported SQL schema into MySQL container.

---

## MySQL Container Connection

Problem:

Incorrect database host.

Solution:

Changed:

```
localhost
```

to:

```
mysql
```

because of Docker networking.

---

# DevOps Skills Demonstrated

✅ Git workflow  
✅ GitHub repository management  
✅ Docker containerization  
✅ Docker Compose orchestration  
✅ Container networking  
✅ Database persistence  
✅ CI pipeline automation  
✅ Docker Hub image publishing  

---

# Future Improvements

- Deploy on AWS EC2
- Add Continuous Deployment
- Add HTTPS using Nginx
- Add monitoring
- Add Kubernetes deployment
- Add image version tagging

---

# Author

Sathvika

Employee Management System - DevOps Project