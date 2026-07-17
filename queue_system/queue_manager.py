import uuid
from datetime import datetime
from database.database import Database


class QueueManager:

    def __init__(self):
        self.db = Database()

    def enqueue(self, command, max_retries=3):

        job_id = str(uuid.uuid4())
        now = datetime.now().isoformat()

        self.db.cursor.execute(
            """
            INSERT INTO jobs
            (id, command, state, attempts, max_retries, created_at, updated_at, run_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                job_id,
                command,
                "pending",
                0,
                max_retries,
                now,
                now,
                0
            )
        )

        self.db.connection.commit()

        return job_id

    def list_jobs(self, state=None):

        if state:
            self.db.cursor.execute(
                "SELECT * FROM jobs WHERE state=?",
                (state,)
            )
        else:
            self.db.cursor.execute(
                "SELECT * FROM jobs"
            )

        return self.db.cursor.fetchall()

    def status(self):

        states = [
            "pending",
            "processing",
            "completed",
            "failed",
            "dead"
        ]

        result = {}

        for state in states:

            self.db.cursor.execute(
                "SELECT COUNT(*) FROM jobs WHERE state=?",
                (state,)
            )

            result[state] = self.db.cursor.fetchone()[0]

        return result
    
    def move_to_dead(self, job_id):

        self.db.cursor.execute(
        """
        UPDATE jobs
        SET state='dead'
        WHERE id=?
        """,
        (job_id,)
        )

        self.db.connection.commit()


    def get_pending_job(self):

        import time

        self.db.cursor.execute(
        """
        SELECT *
        FROM jobs
        WHERE state='pending'
        AND run_at<=?
        ORDER BY created_at
        LIMIT 1
        """,
        (time.time(),)
        )

        return self.db.cursor.fetchone()


    def mark_processing(self, job_id):

        self.db.cursor.execute(
        """
        UPDATE jobs
        SET state='processing'
        WHERE id=?
        """,
        (job_id,)
        )

        self.db.connection.commit()


    def mark_completed(self, job_id):

        self.db.cursor.execute(
        """
        UPDATE jobs
        SET state='completed'
        WHERE id=?
        """,
        (job_id,)
        )

        self.db.connection.commit()
    def dlq_list(self):
        return self.list_jobs("dead")


    def retry_dead_job(self, job_id):

        self.db.cursor.execute(
        """
        UPDATE jobs
        SET state='pending',
            attempts=0,
            run_at=0
        WHERE id=?
        """,
        (job_id,)
        )

        self.db.connection.commit()