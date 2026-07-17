import json
import os
import subprocess
import sys


PID_FILE = "data/workers.json"


class WorkerManager:

    def __init__(self):

        if not os.path.exists(PID_FILE):
            with open(PID_FILE, "w") as f:
                json.dump([], f)

    def _load(self):
        with open(PID_FILE, "r") as f:
            return json.load(f)

    def _save(self, pids):
        with open(PID_FILE, "w") as f:
            json.dump(pids, f, indent=4)

    def start_workers(self, count):

        pids = self._load()

        for _ in range(count):

            process = subprocess.Popen(
                [sys.executable, "main.py", "worker"],
                creationflags=subprocess.CREATE_NEW_CONSOLE
            )

            pids.append(process.pid)

        self._save(pids)

        print(f"{count} worker(s) started.")

    def stop_workers(self):

        import psutil

        pids = self._load()

        for pid in pids:

            try:
                psutil.Process(pid).terminate()
            except:
                pass

        self._save([])

        print("All workers stopped.")

    def worker_count(self):

        import psutil

        alive = 0

        for pid in self._load():

            if psutil.pid_exists(pid):
                alive += 1

        return alive