from utils.storage import load_json, save_json

class Task:
    FILE = "data/tasks.json"
    _id_counter = 1

    def __init__(self, title, assigned_to, project_id, status="Pending", task_id=None):
        self.id = task_id or Task._id_counter
        self.title = title
        self.assigned_to = assigned_to
        self.project_id = project_id
        self.status = status
        if task_id is None:
            Task._id_counter += 1

    def __str__(self):
        return f"{self.id}: {self.title} [{self.status}] Assigned to: {self.assigned_to}"

    @classmethod
    def load_tasks(cls):
        data = load_json(cls.FILE)
        tasks = []
        for t in data:
            tasks.append(Task(t['title'], t['assigned_to'], t['project_id'], t['status'], t['id']))
        if tasks:
            cls._id_counter = max(t.id for t in tasks) + 1
        return tasks

    @classmethod
    def save_tasks(cls, tasks):
        data = [{"id": t.id, "title": t.title, "assigned_to": t.assigned_to, "project_id": t.project_id, "status": t.status} for t in tasks]
        save_json(cls.FILE, data)