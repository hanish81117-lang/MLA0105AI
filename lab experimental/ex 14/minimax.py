# Ex 14: Minimax for Tic-Tac-Toe
WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6),
        (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]

def minimax(b, turn):
    w = winner(b)
    if w:
        return (1 if w == "X" else -1), None
    if " " not in b:
        return 0, None
    results = []
    for i in range(9):
        if b[i] == " ":
            b[i] = turn
            score, _ = minimax(b, "O" if turn == "X" else "X")
            b[i] = " "
            results.append((score, i))
    pick = max if turn == "X" else min
    return pick(results, key=lambda r: r[0])

def show(b):
    for r in (0, 3, 6):
        print("  ", " | ".join(c if c != " " else "."
                               for c in b[r:r+3]))

board = ["X", "O", "X",
         " ", "O", " ",
         " ", " ", " "]
print("Current board (X to play):")
show(board)
score, move = minimax(board, "X")
board[move] = "X"
print("\nAI chooses position", move + 1, " score =", score)
show(board)
