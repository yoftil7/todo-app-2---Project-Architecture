from models.task import Task


class TaskService:
    def __init__(self, storage):
        self.storage = storage

    def add_task(self, description):
        tasks = self.storage.get_all()
        new_id = 1 if not tasks else tasks[-1].id + 1
        new_task = Task(new_id, description)
        tasks.append(new_task)
        self.storage.save_all(tasks)
        return new_task

    def delete_task(self, task_id):
        tasks = self.storage.get_all()
        new_tasks = [task for task in tasks if task.id != task_id]
        self.storage.save_all(new_tasks)

    def list_all(self):
        return self.storage.get_all()

    def complete_task(self, task_id):
        tasks = self.storage.get_all()
        for task in tasks:
            if task.id == task_id:
                task.completed = True
                self.storage.save_all(tasks)
                return task
        return None
