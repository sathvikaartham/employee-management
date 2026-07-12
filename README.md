# Employee Management System - DevOps Project

![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![GitHub
Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-success)
![Python](https://img.shields.io/badge/Python-Flask-yellow)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

A full-stack **Employee Management System** built using **Flask, MySQL,
Docker, Docker Compose, GitHub Actions, and Docker Hub** to demonstrate
modern DevOps practices.

### Key Features

-   User Authentication
-   Employee Management
-   Leave Management
-   REST APIs
-   Dockerized Frontend, Backend, and Database
-   Docker Compose Orchestration
-   GitHub Actions CI Pipeline
-   Automatic Docker Hub Image Publishing
-   Persistent MySQL Storage

------------------------------------------------------------------------

## Architecture

``` text
Developer
    |
    v
Git
    |
    v
GitHub
    |
    v
GitHub Actions
    |
    +--> Build Backend Image
    |
    +--> Build Frontend Image
    |
    +--> Push Images to Docker Hub
    |
    v
Docker Hub

Local Deployment
----------------
docker compose up --build

+---------------------+
|     Frontend        |
|     Nginx           |
+----------+----------+
           |
           v
+---------------------+
| Flask Backend       |
+----------+----------+
           |
           v
+---------------------+
| MySQL 8 Database    |
+---------------------+
```

------------------------------------------------------------------------

## Tech Stack

### Frontend

-   HTML
-   CSS
-   JavaScript
-   Nginx

### Backend

-   Python
-   Flask
-   Flask-CORS
-   mysql-connector-python

### Database

-   MySQL 8

### DevOps

-   Git
-   GitHub
-   Docker
-   Docker Compose
-   GitHub Actions
-   Docker Hub

------------------------------------------------------------------------

## Project Structure

``` text
employee-management/
├── backend/
│   ├── app.py
│   ├── routes.py
│   ├── database.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── dashboard.html
│   ├── employees.html
│   ├── leave.html
│   ├── leave_history.html
│   ├── add_employee.html
│   ├── css/
│   ├── js/
│   └── Dockerfile
├── employee_management.sql
├── docker-compose.yml
├── README.md
└── .github/
    └── workflows/
        └── docker.yml
```

------------------------------------------------------------------------

## REST APIs

  Method   Endpoint       Description
  -------- -------------- ---------------------
  POST     `/login`       Login
  GET      `/employees`   View employees
  POST     `/employees`   Add employee
  GET      `/leave`       View leave requests
  POST     `/leave`       Apply leave

------------------------------------------------------------------------

## Docker

### Build & Run

``` bash
docker compose up --build
```

### Stop

``` bash
docker compose down
```

------------------------------------------------------------------------

## Container Networking

The backend connects to MySQL using the Docker service name:

``` python
host="mysql"
```

instead of `localhost`, leveraging Docker Compose networking.

------------------------------------------------------------------------

## Persistent Storage

``` yaml
volumes:
  - mysql-data:/var/lib/mysql
```

------------------------------------------------------------------------

## GitHub Actions CI/CD

On every push to `main`:

1.  Checkout repository
2.  Build backend image
3.  Build frontend image
4.  Login to Docker Hub
5.  Push Docker images
6.  Validate Docker Compose

------------------------------------------------------------------------

## Docker Hub Images

-   `sathvikaartham/employee-management-backend`
-   `sathvikaartham/employee-management-frontend`

------------------------------------------------------------------------

## Run Locally

``` bash
git clone https://github.com/sathvikaartham/employee-management.git
cd employee-management
docker compose up --build
```

Frontend:

    http://localhost:8080

Backend:

    http://localhost:5001

------------------------------------------------------------------------

## Sample Login

``` bash
curl -X POST http://localhost:5001/login \
-H "Content-Type: application/json" \
-d '{"email":"sathvika@gmail.com","password":"123456"}'
```

------------------------------------------------------------------------

## Challenges Solved

-   Fixed frontend blank screen
-   Resolved Flask connectivity issues
-   Imported MySQL schema into Docker database
-   Fixed Docker networking (`mysql` service hostname)
-   Added MySQL health checks
-   Automated Docker image publishing

------------------------------------------------------------------------

## DevOps Skills Demonstrated

-   Git & GitHub
-   Docker
-   Docker Compose
-   Container Networking
-   Persistent Volumes
-   MySQL Integration
-   GitHub Actions CI
-   Docker Hub Registry
-   Image Publishing Automation

------------------------------------------------------------------------

## Future Enhancements

-   Continuous Deployment (AWS EC2)
-   HTTPS with Nginx
-   Reverse Proxy
-   Kubernetes
-   Monitoring (Prometheus/Grafana)

------------------------------------------------------------------------

## Author

**Sathvika Artham**

GitHub: https://github.com/sathvikaartham

------------------------------------------------------------------------

## License

This project is licensed under the MIT License.
