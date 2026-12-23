class Board:
    def __init__(self):
        self.columns = {'todo': [], 'in_progress': [], 'done': []}

    def add_task(self, task):
        self.columns[task.status].append(task)

    def show(self):
        for col, tasks in self.columns.items():
            print(f'{col}: {len(tasks)}')
