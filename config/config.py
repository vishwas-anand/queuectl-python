import json
import os


CONFIG_PATH = os.path.join("config", "config.json")


class ConfigManager:

    DEFAULT_CONFIG = {
        "max_retries": 3,
        "backoff_base": 2,
        "poll_interval": 2
    }

    def __init__(self):

        if not os.path.exists(CONFIG_PATH):
            with open(CONFIG_PATH, "w") as f:
                json.dump(self.DEFAULT_CONFIG, f, indent=4)

    def load(self):
        with open(CONFIG_PATH, "r") as f:
            return json.load(f)

    def save(self, config):
        with open(CONFIG_PATH, "w") as f:
            json.dump(config, f, indent=4)

    def get(self, key):
        return self.load().get(key)

    def set(self, key, value):
        config = self.load()
        config[key] = value
        self.save(config)