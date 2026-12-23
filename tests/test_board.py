from board import Board

def test_board_columns():
    board = Board()
    assert 'todo' in board.columns
    assert 'in_progress' in board.columns
    assert 'done' in board.columns

if __name__ == '__main__':
    test_board_columns()
    print('Тест пройден')
