# AI DevOps Incident Agent

An agent-style FastAPI app that analyzes Kubernetes incidents such as CrashLoopBackOff, ImagePullBackOff, OOMKilled, Pending pods, PVC mount failures, and Service selector mismatches.

## Features

- Incident analysis endpoint
- Rule-based root cause engine
- Suggested kubectl commands
- Optional log/event input
- Mock examples for interview demos
- Dockerfile, tests, CI

## Why this project is strong

This project combines GenAI-style agent reasoning with Kubernetes troubleshooting. It is useful for AI Engineer, DevOps Engineer, MLOps Engineer, and Platform Engineer interviews.

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Example Request

```bash
curl -X POST "http://127.0.0.1:8000/analyze"   -H "Content-Type: application/json"   -d '{
    "pod_name":"payment-api-7d9",
    "namespace":"prod",
    "status":"CrashLoopBackOff",
    "logs":"ModuleNotFoundError: No module named app",
    "events":"Back-off restarting failed container"
  }'
```

## GitHub Push

```bash
git init
git add .
git commit -m "Initial commit: AI DevOps incident agent"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ai-devops-incident-agent.git
git push -u origin main
```
