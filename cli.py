import typer
from worker.worker_manager import WorkerManager
from queue_system.queue_manager import QueueManager
from worker.worker import Worker

app = typer.Typer()

queue = QueueManager()
manager = WorkerManager()

@app.command()
def enqueue(command: str):
    job = queue.enqueue(command)
    print(f"Job Added: {job}")


@app.command()
def list(state: str = None):

    jobs = queue.list_jobs(state)

    if not jobs:
        print("No jobs found.")
        return

    for job in jobs:
        print(job)
@app.command("dlq-list")
def dlq_list():

    jobs = queue.dlq_list()

    if not jobs:
        print("DLQ Empty")
        return

    for job in jobs:
        print(job)


@app.command("dlq-retry")
def dlq_retry(job_id: str):

    queue.retry_dead_job(job_id)

    print("Job moved back to pending.")
@app.command("config-get")
def config_get():
    from config.config import ConfigManager

    cfg = ConfigManager()

    print(cfg.load())


@app.command("config-set")
def config_set(key: str, value: int):

    from config.config import ConfigManager

    cfg = ConfigManager()

    cfg.set(key, value)

    print("Config Updated")

@app.command()
def status():
    print(queue.status())


@app.command()
def worker():
    print("Worker Started...")
    Worker().execute()
@app.command("worker-start")
def worker_start(count: int = 1):
    manager.start_workers(count)


@app.command("worker-stop")
def worker_stop():
    manager.stop_workers()


@app.command("workers")
def workers():
    print(f"Running Workers: {manager.worker_count()}")

if __name__ == "__main__":
    app()