class TaskList:
    def __init__(self):
        self.tasks = []
        

    def add_task(self, task_name):
        self.tasks.append(task_name)

    def remove_task(self, index):
        self.tasks.remove(self.tasks[index])

    def clear_tasks(self):
        self.tasks = []

    def complete_task(self, index):
        print("Great job completing the task: " + self.tasks[index])
        self.remove_task(index)
        