# UptimeDoc


> Self-hosted website uptime and downtime monitoring platform built with FastAPI, Docker, SQLite, and AWS EC2.

UptimeDoc is a lightweight monitoring platform that periodically checks websites, measures response time, tracks availability status, records incidents, and provides a web dashboard for monitoring website health.

The project was built to practice real-world DevOps concepts including containerization, Docker networking and volumes, Linux administration, application deployment, health checks, persistent storage, and Git-based project management.

---
<p align="center">
  <img src=""C:\Users\Dell\Downloads\Screenshot 2026-12-24 122412.jpg"" alt="UptimeDoc Monitoring Dashboard" width="100%">
</p>

<p align="center">
  <b>UptimeDoc — Website Uptime & Downtime Monitoring Dashboard</b>
</p>

## 🚀 Features

- **Website monitoring** — periodically checks registered websites.
- **UP/DOWN detection** — determines whether a website is responding successfully.
- **Response-time measurement** — records HTTP response time in milliseconds.
- **Automatic monitoring loop** — performs checks every 30 seconds.
- **Incident tracking** — records status changes as incidents.
- **REST API** — manage websites and retrieve monitoring information.
- **Web dashboard** — view monitored websites, status, response time, and incidents.
- **Health endpoint** — exposes `/health` for application/container health verification.
- **SQLite persistence** — stores websites and incidents locally.
- **Dockerized deployment** — runs the application as a container.
- **Docker volume persistence** — database data survives container recreation.
- **AWS EC2 deployment** — deployed and tested on an Ubuntu EC2 instance.

---

## 🏗️ Architecture

```text
                    ┌──────────────────────┐
                    │      User Browser    │
                    └──────────┬───────────┘
                               │
                               │ HTTP :8000
                               ▼
                    ┌──────────────────────┐
                    │    Docker Container  │
                    │                      │
                    │      UptimeDoc       │
                    │      FastAPI         │
                    │                      │
                    │  ┌────────────────┐  │
                    │  │ Monitoring     │  │
                    │  │ Loop           │  │
                    │  └───────┬────────┘  │
                    │          │           │
                    │          ▼           │
                    │     HTTP Checks      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │     External Sites   │
                    │ Google / APIs / etc. │
                    └──────────────────────┘

                               │
                               ▼

                    ┌──────────────────────┐
                    │    Docker Volume     │
                    │                      │
                    │  SQLite Database     │
                    │  websites            │
                    │  incidents           │
                    └──────────────────────┘
```

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API and web application |
| Uvicorn | ASGI application server |
| HTTPX | Website health checks |
| SQLite | Persistent application database |
| Jinja2 | HTML/template support |
| HTML/CSS/JavaScript | Monitoring dashboard |
| Docker | Application containerization |
| Docker Volumes | Persistent database storage |
| Linux | Server environment |
| AWS EC2 | Cloud deployment |
| Git | Version control |
| GitHub | Source-code hosting |

---

## 📁 Project Structure

```text
UptimeDoc/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── monitor.py
│   ├── database.py
│   ├── models.py
│   │
│   └── templates/
│       └── index.html
│
├── tests/
│   └── test_monitor.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

---

## 🔄 How UptimeDoc Works

### 1. Register a website

A website can be registered through the REST API.

Example:

```http
POST /websites
```

Request:

```json
{
  "name": "Google",
  "url": "https://www.google.com"
}
```

---

### 2. Store website information

UptimeDoc stores registered websites in SQLite.

Each website contains information such as:

- Name
- URL
- Current status
- Response time
- Last checked timestamp

---

### 3. Monitoring loop

The application runs a background monitoring loop.

Every **30 seconds**, UptimeDoc:

1. Retrieves registered websites.
2. Sends an HTTP request to each website.
3. Measures response time.
4. Determines whether the website is UP or DOWN.
5. Updates the database.
6. Records a new incident when the status changes.

---

### 4. Incident detection

When a website changes status, UptimeDoc records an incident.

For example:

```text
Google
UP → DOWN
```

creates a downtime incident.

When it recovers:

```text
Google
DOWN → UP
```

another status-change event is recorded.

---

## 🔌 API Endpoints

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "application": "UptimeDoc"
}
```

Useful for verifying that the application is running.

---

### Add Website

```http
POST /websites
```

Example request:

```json
{
  "name": "Google",
  "url": "https://www.google.com"
}
```

---

### List Websites

```http
GET /websites
```

Returns all registered websites and their current monitoring state.

---

### Manually Check Website

```http
POST /websites/{website_id}/check
```

Triggers an immediate health check for a specific website.

---

### List Incidents

```http
GET /incidents
```

Returns recorded website status-change incidents.

---

### Dashboard

```http
GET /
```

Provides the UptimeDoc monitoring dashboard.

---

## 🐳 Docker

UptimeDoc is packaged as a Docker image so that the application and its dependencies can be deployed consistently across environments.

### Build the image

```bash
docker build -t uptimedoc:v1 .
```

### Run the container

```bash
docker run -d \
  --name uptimedoc \
  -p 8000:8000 \
  -v uptimedoc-data:/app/data \
  --restart unless-stopped \
  uptimedoc:v1
```

### Check running containers

```bash
docker ps
```

### View application logs

```bash
docker logs uptimedoc
```

### Follow logs

```bash
docker logs -f uptimedoc
```

### Check container resource usage

```bash
docker stats uptimedoc
```

---

## 💾 Persistent Storage

The application uses SQLite for storing monitoring data.

The database is mounted through a Docker volume:

```text
uptimedoc-data → /app/data
```

This prevents the database from being lost when the application container is recreated.

The database path is configurable through:

```text
UPTIMEDOC_DB
```

Default Docker configuration:

```text
/app/data/uptimedoc.db
```

---

## ☁️ AWS EC2 Deployment

UptimeDoc was deployed on an Ubuntu-based AWS EC2 instance.

High-level deployment flow:

```text
Developer
    │
    ▼
GitHub
    │
    ▼
AWS EC2
    │
    ▼
Docker Image
    │
    ▼
UptimeDoc Container
    │
    ▼
Port 8000
    │
    ▼
Web Dashboard
```

### EC2 setup

Docker was installed on the Ubuntu server and configured to run as a system service.

The application was then built as a Docker image and deployed as a container.

---

## 🔍 Application Verification

The application can be verified using:

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "healthy",
  "application": "UptimeDoc"
}
```

Docker-level verification:

```bash
docker ps
docker logs uptimedoc
docker stats uptimedoc
```

---

## 🧪 Local Development

Clone the repository:

```bash
git clone https://github.com/ojaslan/uptimedoc.git
cd uptimedoc
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open:

```text
http://localhost:8000
```

API documentation:

```text
http://localhost:8000/docs
```

---

## 🐳 Running with Docker Compose

Build and start the application:

```bash
docker compose up -d --build
```

View running services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

---

## 📊 Monitoring Flow

```text
Registered Website
        │
        ▼
Monitoring Loop
        │
        ▼
HTTP Request
        │
        ├───────────────┐
        │               │
        ▼               ▼
    Successful        Failed
        │               │
        ▼               ▼
       UP              DOWN
        │               │
        └───────┬───────┘
                ▼
        Measure Response Time
                │
                ▼
          Update SQLite
                │
                ▼
       Detect Status Change
                │
                ▼
        Create Incident
```

---

## 🧠 DevOps Concepts Demonstrated

This project was developed as a practical DevOps learning project and demonstrates:

- Linux server administration
- Git and GitHub
- Python application deployment
- REST APIs
- Docker image creation
- Docker containers
- Docker volumes
- Container port mapping
- Container restart policies
- Docker logs
- Docker resource monitoring
- Application health checks
- Persistent storage
- AWS EC2 deployment
- Environment-based configuration
- Basic automated monitoring
- Infrastructure/application troubleshooting

---

## 🔐 Security Considerations

This project is intended as a learning and portfolio project.

Before using UptimeDoc as a production internet-facing monitoring service, additional security controls should be implemented, including:

- Authentication and authorization
- HTTPS/TLS
- Secure secret management
- Rate limiting
- Input validation
- SSRF protection for monitored URLs
- Protection against requests to private/internal network addresses
- Stronger database handling
- Production-grade observability
- Reverse proxy configuration

---

## 🚧 Future Improvements

Potential improvements include:

- User authentication
- Email alerts
- Slack/Discord notifications
- Uptime percentage calculations
- Response-time charts
- Historical monitoring data
- Configurable monitoring intervals
- Retry logic
- Maintenance windows
- Docker healthcheck
- Prometheus metrics
- Grafana dashboards
- CI/CD with GitHub Actions
- Terraform-based AWS infrastructure
- HTTPS with Nginx
- PostgreSQL support
- Multi-user monitoring
- Production-grade security controls

---

## 🎯 Project Goals

UptimeDoc was created to move beyond simply running Docker commands and instead build a complete application that demonstrates how a DevOps engineer can:

1. Develop an application.
2. Package it into a Docker image.
3. Run it as a container.
4. Persist application data using Docker volumes.
5. Deploy the application to a cloud VM.
6. Monitor container health and resources.
7. Manage the project using Git and GitHub.
8. Design a foundation that can later be extended into a production monitoring platform.

---

## 👨‍💻 Author

**Ojas Lanjekar**

BSc Data Science — SPPU

Focused on:

- DevOps
- Cloud Engineering
- SRE
- AWS
- Docker
- Kubernetes
- Infrastructure Automation

---

## ⭐ Project Status

**Current status:** Working prototype deployed on AWS EC2 using Docker.

The project is actively being improved as part of a hands-on DevOps learning journey.
