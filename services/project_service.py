class ProjectService:
    def __init__(self, project_repository):
        self.project_repository = project_repository

    def get_project(self, project_id: str):
        return self.project_repository.get_project(project_id)
