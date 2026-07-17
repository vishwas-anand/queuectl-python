import time

from utils.backoff import calculate_backoff
from config.config import ConfigManager


class RetryManager:

    def __init__(self):
        self.config = ConfigManager()

    def retry_job(self, queue_manager, job):

        attempts = job[3] + 1
        max_retries = job[4]

        if attempts > max_retries:
            queue_manager.move_to_dead(job[0])
            return

        base = self.config.get("backoff_base")
        delay = calculate_backoff(base, attempts)

        run_at = time.time() + delay

        queue_manager.db.cursor.execute(
            """
            UPDATE jobs
            SET state=?,
                attempts=?,
                run_at=?
            WHERE id=?
            """,
            (
                "pending",
                attempts,
                run_at,
                job[0]
            )
        )

        queue_manager.db.connection.commit()
        