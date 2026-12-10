def check_winner(board):

    winning_combinations=[
        [(0,0),(0,1),(0,2)],
        [(1,0),(1,1),(1,2)],
        [(2,0),(2,1),(2,2)],

        [(0,0),(1,0),(2,0)],
        [(0,1),(1,1),(2,1)],
        [(0,2),(1,2),(2,2)],

        [(0,0),(1,1),(2,2)],
        [(0,2),(1,1),(2,0)],
        ]
    for combination in winning_combinations:
        a,b,c=combination
        if(board[a[0]][b[1]]!="" and board[a[0]][a[1]] == board[b[0]][b[1]] == board[c[0]][c[1]]):
            return board[a[0]][a[1]]
    return None
board=[["X","X",""],
       ["","",""],
       ["","",""]
       ]
       
winner_status=check_winner(board)
print(winner_status)
