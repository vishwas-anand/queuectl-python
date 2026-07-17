# 🚀 QueueCTL - CLI Based Background Job Queue System

A production-inspired **CLI-based Background Job Queue System** built in **Python**.

QueueCTL allows users to enqueue shell commands, execute them using background worker processes, automatically retry failed jobs using exponential backoff, and move permanently failed jobs to a Dead Letter Queue (DLQ). Job information is stored persistently using SQLite.

---

# ✨ Features

- ✅ CLI-based job management
- ✅ Persistent SQLite storage
- ✅ Multiple worker processes
- ✅ Background job execution
- ✅ Automatic retry mechanism
- ✅ Exponential backoff
- ✅ Dead Letter Queue (DLQ)
- ✅ Retry failed jobs from DLQ
- ✅ Configuration management
- ✅ Job status monitoring
- ✅ Job filtering by state

---

# 🛠 Tech Stack

- Python 3.12
- SQLite
- Typer (CLI Framework)
- psutil (Worker Management)

---

# 📁 Project Structure

```
queuectl/
│
├── config/
│   ├── config.py
│   └── config.json
│
├── data/
│   ├── jobs.db
│   └── workers.json
│
├── database/
│   └── database.py
│
├── queue_system/
│   └── queue_manager.py
│
├── worker/
│   ├── worker.py
│   └── worker_manager.py
│
├── cli.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/queuectl-python.git
```

Move inside the project

```bash
cd queuectl-python
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🚀 Usage

## Add a Job

```bash
python cli.py enqueue "echo Hello World"
```

---

## Start Workers

```bash
python cli.py worker-start --count 2
```

---

## Stop Workers

```bash
python cli.py worker-stop
```

---

## Show Active Workers

```bash
python cli.py workers
```

---

## Show Queue Status

```bash
python cli.py status
```

---

## List All Jobs

```bash
python cli.py list
```

---

## List Jobs by State

```bash
python cli.py list --state completed

python cli.py list --state pending

python cli.py list --state dead
```

---

## Dead Letter Queue

View Dead Jobs

```bash
python cli.py dlq-list
```

Retry Dead Job

```bash
python cli.py dlq-retry <job_id>
```

---

## Configuration

Get Current Configuration

```bash
python cli.py config-get
```

Update Configuration

```bash
python cli.py config-set max_retries 5
```

---

# 🔄 Job Lifecycle

```
Pending
   │
   ▼
Processing
   │
   ├──────────────► Completed
   │
   ▼
Failed
   │
Retry using Exponential Backoff
   │
   ▼
Pending
   │
   ▼
Dead Letter Queue
```

---

# 🏗 Architecture

The project is divided into separate modules to keep responsibilities isolated.

- **CLI** handles user commands.
- **Queue Manager** manages job lifecycle.
- **Worker** continuously processes pending jobs.
- **Worker Manager** starts, stops and monitors multiple workers.
- **SQLite Database** stores all job information persistently.
- **Configuration Manager** manages retry count and polling configuration.

---

# 🧪 Testing

The following scenarios were successfully verified.

- ✔ Successful job execution
- ✔ Failed job retries automatically
- ✔ Exponential backoff applied
- ✔ Jobs move to Dead Letter Queue after maximum retries
- ✔ Retry jobs from DLQ
- ✔ Multiple workers process jobs
- ✔ Persistent storage across application restart
- ✔ Configuration update through CLI

---

# 📌 Assumptions

- SQLite is used as persistent storage for simplicity and portability.
- Worker processes execute shell commands available on the host machine.
- Configuration values are stored in a JSON configuration file.
- Multiple workers can safely process jobs in parallel.

---

# ⚠️ Known Limitations

- Worker output is displayed in the terminal instead of being written to log files.
- Job priority scheduling is not implemented.
- Delayed/scheduled jobs beyond retry backoff are not supported.

---

# 🎥 Demo

Demo Video Link:

```
Add Google Drive Link Here
```

---

