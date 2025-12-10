# ⭐ Health Monitor – Azure Function (Python)

A production-ready **timer-triggered Azure Function** that logs scheduled health-checks into **Application Insights** using Python.  
This project demonstrates real-world cloud engineering skills across Azure Functions, monitoring, deployments, observability, and GitHub project structure.

---

## 📚 Table of Contents
- Overview
- What This Function Does
- Tech Stack
- Architecture
- Project Structure
- Monitoring Output
- Local Development
- Deploying to Azure
- Future Enhancements
## 🔍 Overview
This Azure Function runs on a schedule and performs health-checks — logging each execution into **Application Insights** for analysis using **KQL queries** and dashboards.

It demonstrates:

✔ Azure Functions (Python, v4)  
✔ Logging + Observability using Application Insights  
✔ Azure Dev tooling (Functions Core Tools, VS Code)  
✔ GitHub-ready project structure  
✔ Cloud monitoring best practices  

---

## 🚀 What This Function Does
Every 5 minutes, the timer trigger executes a Python function that:

- Logs the current execution timestamp  
- Tracks run duration  
- Emits structured logs into Application Insights  
- Can be extended to:  
  ✓ Ping APIs  
  ✓ Check Service Bus queues / DLQs  
  ✓ Validate storage or database connectivity  
  ✓ Trigger alerts on failure  

This is a foundation for **site reliability monitoring** in real cloud systems.
## 🧱 Tech Stack

| Component | Technology |
|----------|------------|
| **Cloud** | Azure |
| **Runtime** | Python 3.10 |
| **Compute** | Azure Functions (Timer Trigger) |
| **Plan** | Linux Consumption |
| **Monitoring** | Application Insights + KQL |
| **Source Control** | Git & GitHub |
| **Tools** | VS Code, Azure Functions Core Tools |
## 🏗 Architecture

<img src="docs/architecture.png" width="80%" alt="Architecture diagram" />

**Flow:**
1. Timer trigger activates every 5 minutes  
2. Python function runs health-check logic  
3. Logs sent to Application Insights  
4. Dashboard + KQL queries show performance trends  

---
## 🗂 Project Structure

health-monitor-func/
│
├── function_app.py          # Main Python function (timer trigger)
├── host.json                # Global host configuration
├── local.settings.json      # Local dev settings (excluded from GitHub)
├── requirements.txt         # Python dependencies
├── .funcignore              # Deployment ignore rules
├── .gitignore               # Git ignore rules
└── docs/
    ├── architecture.png     # Architecture diagram
    └── screenshots/
        └── app_insights_dark.png   # Monitoring screenshot
        ## 📊 Application Insights – Monitoring Output

Below is a **real execution screenshot** from Application Insights (dark mode), showing the timer-triggered function running every 5 minutes and logging duration metrics.

<p align="center">
  <img src="docs/screenshots/app_insights_dark.png" width="100%" alt="Application Insights log chart (dark mode)" />
</p>

---## 💻 Local Development

### 1️⃣ Install dependencies
pip install -r requirements.txt

### 2️⃣ Run locally
func start

### 3️⃣ Example local.settings.json (not committed to GitHub)
{
  "IsEncrypted": false,
  "Values": {
    "AzureWebJobsStorage": "UseDevelopmentStorage=true",
    "FUNCTIONS_WORKER_RUNTIME": "python"
  }
}

---## 🚀 Deploying to Azure

### 1️⃣ Login
az login

### 2️⃣ Deploy
func azure functionapp publish <YOUR_FUNCTION_APP_NAME>

### 3️⃣ View Logs (Azure Portal → Application Insights → Logs)

Example KQL:
traces
| where timestamp > ago(12h)
| summarize count() by bin(timestamp, 10m)

---
## 🔮 Future Enhancements

| Feature | Status |
|--------|--------|
| API health checks | ⏳ Planned |
| Service Bus queue validation | ⏳ Planned |
| Slack / Teams alerting | ⏳ Planned |
| Error rate dashboards | ⏳ Planned |
| GitHub Actions CI/CD | ⏳ Planned |

---

## 🏁 Summary
This project showcases a **real-world cloud engineering workflow**:

✔ Azure Functions  
✔ Monitoring + Observability  
✔ KQL insights  
✔ GitHub project structure  
✔ Deployed & hosted in Azure  

Perfect for recruiters, SRE roles, and your cloud portfolio.

---