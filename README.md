# AI Auto-Recovery Server (Self-Healing AIOps Lab)

Autonomous server monitoring and self-healing system built with Python, Docker Compose, and a local Large Language Model (Ollama / Qwen) for offline anomaly diagnosis, automated remediation, post-action validation, and rollback safety.

## Overview

This project implements a closed-loop AIOps recovery pipeline running against a containerized multi-service Linux lab (Nginx web server, MariaDB database, Adminer, and an Ubuntu SSH target). A continuous monitoring daemon collects host and container health telemetry, learns dynamic baselines, detects service failures or resource anomalies, queries a local Ollama LLM for root-cause analysis, executes container/service remediation actions, validates recovery, and rolls back to saved checkpoints if recovery degrades health.

## Architecture & Core Modules

- **`monitoring/`**: Real-time curses TUI dashboard (`monitor.py`, `display.py`), host/container status collection (`status_collector.py`), statistical anomaly detection (`anomaly_detector.py`), SQLite metrics logging (`logger.py`), and experiment/dataset tracking (`experiment_manager.py`, `dataset_builder.py`, `summary_builder.py`).
- **`ai_agent/`**: Local Ollama LLM diagnostic client (`diagnose.py`), evidence gathering (`investigator.py`, `tool_executor.py`), reasoning and strategy memory (`reasoning_engine.py`, `memory.py`), automated action execution (`action_engine.py`), post-fix verification (`validator.py`), and automatic rollback (`rollback_engine.py`).
- **`baseline/` & `checkpoint/`**: Adaptive metric baseline management (`baseline_manager.py`), system health scoring (`health_score.py`), and snapshot checkpoints (`checkpoint.py`).
- **`docker-compose.yml` & `scripts/`**: Reproducible fault-injection lab with Nginx, MariaDB, Adminer, and Ubuntu SSH containers plus helper scripts (`setup.sh`, `simulate-fault.sh`, `recover.sh`, `monitor.sh`).

## Tech Stack

- **Language:** Python 3, Bash
- **Local AI Runtime:** Ollama (Qwen local model via HTTP API)
- **Container Lab:** Docker & Docker Compose (Nginx Alpine, MariaDB 10.11, Ubuntu 22.04 SSH)
- **Monitoring & Storage:** `psutil`, `docker`, `ping3`, `requests`, SQLite, `curses`

## Quick Start

### 1. Prerequisites
- Linux host with Docker & Docker Compose
- Python 3.10+
- [Ollama](https://ollama.com/) running locally with a Qwen model pulled (e.g., `ollama pull qwen2.5:3b`)

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with your local lab credentials and Ollama model name
```

### 3. Start the Target Services
```bash
bash scripts/setup.sh
```

### 4. Run the Self-Healing Monitor
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 monitoring/monitor.py
```

### 5. Simulate a Service Fault
In another terminal, stop one of the target containers (e.g., `webserver`) to observe automated detection, LLM diagnosis, and recovery:
```bash
bash scripts/simulate-fault.sh webserver
```
