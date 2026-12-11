from src.game_logic import check_winner, check_draw
#X wins
def test_x_wins():
    board = [
        ["X", "X", "X"],
        ["O", "", "O"],
        ["", "", ""]
    ]
    assert check_winner(board) == "X"
#O wins diagonally
def test_o_wins():
    board = [
        ["O", "X", "X"],
        ["X", "O", ""],
        ["", "", "O"]
    ]
    assert check_winner(board) == "O"
#No winner
def test_no_winner():
    board = [
        ["X", "O", ""],
        ["", "X", ""],
        ["O", "", ""]
    ]
    assert check_winner(board) is None
#Draw
def test_draw():
    board = [
        ["X", "O", "X"],
        ["X", "O", "O"],
        ["O", "X", "X"]
    ]
    assert check_draw(board) is True
#Board is not full
def test_not_draw():
    board = [
        ["X", "O", ""],
        ["", "X", ""],
        ["O", "", ""]
    ]
    assert check_draw(board) is False
#Completely empty board
def test_empty_board():
    board = [
        ["", "", ""],
        ["", "", ""],
        ["", "", ""]
    ]
    assert check_draw(board) is False
