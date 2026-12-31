# Ex 6: DFS - explore connected locations in a maze
maze = [
    "S.#..",
    ".##..",
    "...#.",
    "#.#..",
    "....G",
]
visited = []
path = []

def dfs(r, c):
    if not (0 <= r < 5 and 0 <= c < 5):
        return False
    if maze[r][c] == "#" or (r, c) in visited:
        return False
    visited.append((r, c))
    path.append((r, c))
    if maze[r][c] == "G":
        return True
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        if dfs(r + dr, c + dc):
            return True
    path.pop()
    return False

print("Maze:")
for row in maze:
    print("  ", " ".join(row))
found = dfs(0, 0)
print("\nGoal found:", found)
print("Cells explored:", len(visited))
print("Path:")
for i in range(0, len(path), 4):
    print("  ", path[i:i+4])
