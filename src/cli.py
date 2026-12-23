from task import Task
from sprint import Sprint
from board import Board

if __name__ == '__main__':
    board = Board()
    task = Task('Собрать требования')
    board.add_task(task)
    sprint = Sprint('Спринт 1')
    sprint.add_task(task)
    board.show()
    print('Agile Personal Planner ready')
