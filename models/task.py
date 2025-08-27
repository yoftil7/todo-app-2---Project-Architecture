class Task:
    def __init__(self, id, description: str, completed: bool = False):
        self.id = id
        self.description = description
        self.completed = completed

    def __repr__(self):
        status = "Done" if self.completed else "Pending"
        return f"[{status}] {self.id}: {self.description}"
