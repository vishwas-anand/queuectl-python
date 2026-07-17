import subprocess
import time

from queue_system.queue_manager import QueueManager
from queue_system.retry_manager import RetryManager


class Worker:

    def __init__(self):

        self.queue = QueueManager()
        self.retry = RetryManager()

    def execute(self):

        while True:

            job = self.queue.get_pending_job()

            if job is None:
                time.sleep(2)
                continue

            self.queue.mark_processing(job[0])

            try:

                result = subprocess.run(
                    job[1],
                    shell=True,
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:

                    self.queue.mark_completed(job[0])

                    print(f"[SUCCESS] {job[0]}")

                else:

                    print(f"[FAILED] {job[0]}")

                    self.retry.retry_job(
                        self.queue,
                        job
                    )

            except Exception:

                self.retry.retry_job(
                    self.queue,
                    job
                )