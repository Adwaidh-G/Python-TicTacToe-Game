import tkinter as tk
root=tk.Tk()
root.title("Tic-Tac-Toe Game")
root.geometry("500x600")
root.configure(bg="#F1F3F5")
current_player="X"
heading=tk.Label(root,text="TIC TAC TOE",fg="#4B8FD3",bg="#F1F3F5",font=("Ariel",24,"bold"))
heading.pack(pady=30)
turn_label=tk.Label(root,text=f"Player X turn",font=("Ariel",14),bg="#F1F3F5",fg="#475569")
turn_label.pack(pady=10)
board_frame=tk.Frame(root,bg="#F1F3F5")
board_frame.pack(pady=20)
def handle_click(button):
    global current_player
    button.config(
        text=current_player,
        state="disabled"
    )
    if current_player=="X":
        current_player="O"
    else:
        current_player="X"
    turn_label.config(text=f"Player {current_player} turn")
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
        button.config(command=lambda b=button: handle_click(b))
root.mainloop()
