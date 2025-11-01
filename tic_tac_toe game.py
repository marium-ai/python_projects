import tkinter as tk
from tkinter import messagebox

# --- Basic setup ---
root = tk.Tk()
root.title("Tic Tac Toe 🕹️")

current_player = "X"
board = [" " for _ in range(9)]
buttons = []

# --- Game logic functions ---
def check_winner(player):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def is_full():
    return " " not in board

def click(index):
    global current_player

    if board[index] != " ":
        return  # spot taken, ignore

    board[index] = current_player
    buttons[index].config(text=current_player, state="disabled")

    if check_winner(current_player):
        messagebox.showinfo("Game Over", f"Player {current_player} wins! 🎉")
        reset_board()
        return
    elif is_full():
        messagebox.showinfo("Game Over", "It's a draw! 🤝")
        reset_board()
        return

    # Switch player
    current_player = "O" if current_player == "X" else "X"

def reset_board():
    global board, current_player
    board = [" " for _ in range(9)]
    current_player = "X"
    for button in buttons:
        button.config(text=" ", state="normal")

# --- UI layout ---
frame = tk.Frame(root)
frame.pack()

for i in range(9):
    button = tk.Button(
        frame, text=" ", font=("Helvetica", 20), width=5, height=2,
        command=lambda i=i: click(i)
    )
    button.grid(row=i//3, column=i%3)
    buttons.append(button)

reset_btn = tk.Button(root, text="Reset Game", font=("Helvetica", 14), command=reset_board)
reset_btn.pack(pady=10)

root.mainloop()
