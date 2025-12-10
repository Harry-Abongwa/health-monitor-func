# Health Monitor – Azure Function (Python)

A **timer-triggered Azure Function** that runs on a schedule and writes health-check logs into **Application Insights**.  

This project shows end-to-end skills in:

- Azure Functions (Python, new programming model)
- Azure Storage & Application Settings
- Application Insights + KQL log analysis
- CI-style deployment using the Azure Functions Core Tools
- GitHub-ready, production-style project structure

---

## 🚀 What this function does

Every **5 minutes**, a timer trigger fires and runs a Python function that:

1. Logs when the health check ran
2. (Optionally) can be extended later to:
   - Call APIs / endpoints
   - Check queue/dead-letter counts
   - Verify connectivity to dependencies
   - Send alerts based on failures

All executions are written to **Application Insights**, where you can query, filter, and build dashboards using **KQL**.

---

## 🧱 Tech Stack

- **Azure Function App**
  - Runtime: **Python | 3.10**
  - Plan: Linux Consumption
  - Trigger: **Timer Trigger**
- **Language:** Python 3.10
- **Azure Functions Python library:** `azure-functions==1.24.0`
- **Logging & Monitoring:** Application Insights (Log Analytics / KQL)
- **Source control:** Git & GitHub
- **Tooling:** Azure Functions Core Tools, VS Code on macOS

---

## 🗂 Project structure

```text
health-monitor-func/
│
├── function_app.py          # Main Python app using new Functions programming model
├── host.json                # Global function host configuration
├── local.settings.json      # Local dev settings (NOT committed to GitHub)
├── requirements.txt         # Python dependencies
├── .funcignore              # Files excluded from deployment
├── .gitignore               # Files excluded from git
└── docs/                    # (optional) diagrams & screenshots
    ├── architecture.png
    └── screenshots/
        └── app_insights_logs.png
        ## 📊 Application Insights – Monitoring Output

Below is a real execution screenshot from Application Insights (dark mode), showing the
timer-triggered function running every 5 minutes and logging request duration metrics.

<p align="center">
  <img src="docs/screenshots/app_insights_dark.png" width="100%" alt="Application Insights log chart (dark mode)" />
</p>