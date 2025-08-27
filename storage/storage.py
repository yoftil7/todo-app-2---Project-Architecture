import json
from pathlib import Path
from models.task import Task


class Storage:
    def __init__(self, filename="tasks.json"):
        self.file = Path(filename)
        if not self.file.exists() or self.file.stat().st_size == 0:
            self._save([])

    def _load(self):
        with open(self.file, "r") as f:
            data = json.load(f)
        return [Task(**item) for item in data]

    def _save(self, tasks):
        with open(self.file, "w") as f:
            json.dump([task.__dict__ for task in tasks], f, indent=2)

    def get_all(self):
        return self._load()

    def save_all(self, tasks):
        self._save(tasks)
