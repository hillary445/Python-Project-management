from utils.storage import load_json, save_json

class Project:
    FILE = "data/projects.json"
    _id_counter = 1

    def __init__(self, title, description, due_date, user_id, project_id=None):
        self.id = project_id or Project._id_counter
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        if project_id is None:
            Project._id_counter += 1

    def __str__(self):
        return f"{self.id}: {self.title} (Due: {self.due_date})"

    @classmethod
    def load_projects(cls):
        data = load_json(cls.FILE)
        projects = []
        for p in data:
            projects.append(Project(p['title'], p['description'], p['due_date'], p['user_id'], p['id']))
        if projects:
            cls._id_counter = max(p.id for p in projects) + 1
        return projects

    @classmethod
    def save_projects(cls, projects):
        data = [{"id": p.id, "title": p.title, "description": p.description, "due_date": p.due_date, "user_id": p.user_id} for p in projects]
        save_json(cls.FILE, data)