import tkinter as tk
from .game_logic import check_winner,check_draw
root=tk.Tk()
root.title("Tic-Tac-Toe Game")
root.geometry("500x700")
root.configure(bg="#F1F3F5")
current_player="X"
game_over=False
board=[["","",""],
       ["","",""],
       ["","",""]
]

heading=tk.Label(root,text="TIC TAC TOE",fg="#4B8FD3",bg="#F1F3F5",font=("Ariel",24,"bold"))
heading.pack(pady=30)
turn_label=tk.Label(root,text=f"Player X turn",font=("Ariel",14),bg="#F1F3F5",fg="#475569")
turn_label.pack(pady=10)
board_frame=tk.Frame(root,bg="#F1F3F5")
board_frame.pack(pady=20)
def handle_click(button,r,c):
    global current_player,board,game_over
    if game_over:
        return 
    button.config(
        text=current_player,
        state="disabled"
    )
    board[r][c]=current_player
    winner_status=check_winner(board)
    if winner_status is not None:
        turn_label.config(text=f"Player {winner_status} Won")
        game_over=True
    elif check_draw(board):
        turn_label.config(text="It's a Draw")
        game_over=True
    elif current_player=="X":
        current_player="O"
        turn_label.config(text=f"Player {current_player} turn")
    else:
        current_player="X"
        turn_label.config(text=f"Player {current_player} turn")
    print(board)
for row in range(3):
    for col in range(3):
        button=tk.Button(
            board_frame,
            text="",
            font=("Ariel",24,"bold"),
            width=5,
            height=2,
        )
        button.grid(
            row=row,
            column=col,
            padx=5,
            pady=5
        )
        button.config(command=lambda b=button,r=row,c=col: handle_click(b,r,c))
def restart_button():
    global current_player,game_over,board
    current_player="X"
    game_over=False
    turn_label.config(text=f"Player {current_player} turn")
    buttons=[]
    for row in range(3):
        for col in range(3):
            board[row][col]=""
            button=tk.Button(
                        board_frame,
                        text="",
                        font=("Ariel",24,"bold"),
                        width=5,
                        height=2,
                    )
            button.grid(
                        row=row,
                        column=col,
                        padx=5,
                        pady=5
                    )
            buttons.append(button)
            button.config(command=lambda b=button,r=row,c=col: handle_click(b,r,c))
    for button in buttons:
        button.config(text="",state="normal")
restart_button=tk.Button(
    root,
    text="Restart Game",
    command=restart_button
)
restart_button.pack(pady=20)
root.mainloop()
      