class TaskService:
    def __init__(self, task_repository):
        self.task_repository = task_repository

    def get_task(self, task_id: str):
        return self.task_repository.get_task(task_id)
