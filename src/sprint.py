class Sprint:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def __repr__(self):
        return f'Sprint({self.name!r}, tasks={len(self.tasks)})'
