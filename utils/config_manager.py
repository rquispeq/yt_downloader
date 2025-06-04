import json
from pathlib import Path

class ConfigManager:
    CONFIG_DIR = Path.home() / '.yt_downloader'
    CONFIG_FILE = CONFIG_DIR / 'config.json'

    def __init__(self):
        #create folder without files inside
        self.CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        self.config = self._load_config()

    def _load_config(self):
        if self.CONFIG_FILE.exists():
            with open(self.CONFIG_FILE, 'r') as f:
                return json.load(f)
        return {}

    def save(self):
        with open(self.CONFIG_FILE, 'w') as f:
            json.dump(self.config, f, indent=4)

    def get(self, key, default=None):
        return str(self.config.get(key, default))

    def set(self, key, value):
        self.config[key] = value
        self.save()
