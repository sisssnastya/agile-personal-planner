class Task:
    def __init__(self, title, priority=1, status='todo'):
        self.title = title
        self.priority = priority
        self.status = status

    def mark_done(self):
        self.status = 'done'

    def __repr__(self):
        return f'Task({self.title!r}, priority={self.priority}, status={self.status!r})'
