import tkinter as tk
import math

board = [[" " for _ in range(3)] for _ in range(3)]

def check_winner(b):
    for row in b:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return row[0], [(b.index(row), i) for i in range(3)]
    for col in range(3):
        if b[0][col] == b[1][col] == b[2][col] and b[0][col] != " ":
            return b[0][col], [(i, col) for i in range(3)]
    if b[0][0] == b[1][1] == b[2][2] and b[0][0] != " ":
        return b[0][0], [(0,0),(1,1),(2,2)]
    if b[0][2] == b[1][1] == b[2][0] and b[0][2] != " ":
        return b[0][2], [(0,2),(1,1),(2,0)]
    return None, []

def is_moves_left(b):
    return any(" " in row for row in b)

def minimax(b, depth, is_maximizing):
    winner, _ = check_winner(b)
    if winner == "O": return 1
    elif winner == "X": return -1
    elif not is_moves_left(b): return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if b[i][j] == " ":
                    b[i][j] = "O"
                    score = minimax(b, depth+1, False)
                    b[i][j] = " "
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if b[i][j] == " ":
                    b[i][j] = "X"
                    score = minimax(b, depth+1, True)
                    b[i][j] = " "
                    best_score = min(score, best_score)
        return best_score

def best_move(b):
    best_score = -math.inf
    move = None
    for i in range(3):
        for j in range(3):
            if b[i][j] == " ":
                b[i][j] = "O"
                score = minimax(b, 0, False)
                b[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move

root = tk.Tk()
root.title("CODSOFT Tic-Tac-Toe AI")
root.geometry("400x500")
root.config(bg="#2C3E50")

status_label = tk.Label(root, text="You are X. AI is O.", font=("Helvetica", 16), bg="#2C3E50", fg="white")
status_label.pack(pady=10)

frame = tk.Frame(root, bg="#2C3E50")
frame.pack()

buttons = [[None for _ in range(3)] for _ in range(3)]

def highlight_winner(cells):
    for (i,j) in cells:
        buttons[i][j].config(bg="#27AE60")

def button_click(i, j):
    if board[i][j] == " " and check_winner(board)[0] is None:
        board[i][j] = "X"
        buttons[i][j].config(text="X", state="disabled", disabledforeground="#3498DB")
        winner, cells = check_winner(board)
        if winner == "X":
            status_label.config(text="You win!")
            highlight_winner(cells)
            return
        if not is_moves_left(board):
            status_label.config(text="It's a draw!")
            return

        move = best_move(board)
        if move:
            board[move[0]][move[1]] = "O"
            buttons[move[0]][move[1]].config(text="O", state="disabled", disabledforeground="#E74C3C")
        winner, cells = check_winner(board)
        if winner == "O":
            status_label.config(text="AI wins!")
            highlight_winner(cells)
        elif not is_moves_left(board):
            status_label.config(text="It's a draw!")

def restart_game():
    global board
    board = [[" " for _ in range(3)] for _ in range(3)]
    status_label.config(text="You are X. AI is O.")
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text=" ", state="normal", bg="#34495E")

for i in range(3):
    for j in range(3):
        btn = tk.Button(frame, text=" ", font=("Helvetica", 24, "bold"), width=5, height=2,
                        bg="#34495E", fg="white", activebackground="#1ABC9C",
                        command=lambda i=i, j=j: button_click(i, j))
        btn.grid(row=i, column=j, padx=5, pady=5)
        buttons[i][j] = btn

restart_button = tk.Button(root, text="Restart Game", font=("Helvetica", 14, "bold"),
                           bg="#E67E22", fg="white", command=restart_game)
restart_button.pack(pady=15)

root.mainloop()