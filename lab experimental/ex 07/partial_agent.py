# Ex 7: Search agent in a partially observable environment
# The agent cannot see the whole grid. It senses only
# the neighbouring cells and builds its own map.
grid = [
    "....",
    ".##.",
    "...#",
    "#...",
]
N = 4
goal = (3, 3)
known = {}            # cell -> True if blocked

def neighbours(r, c):
    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        x, y = r + dr, c + dc
        if 0 <= x < N and 0 <= y < N:
            yield (x, y)

def sense(pos):
    for x, y in neighbours(*pos):
        known[(x, y)] = grid[x][y] == "#"

pos, visited, stack = (0, 0), {(0, 0)}, []
step = 0
while pos != goal:
    sense(pos)
    options = [n for n in neighbours(*pos)
               if not known[n] and n not in visited]
    if options:
        stack.append(pos)
        pos = min(options, key=lambda n:
                  abs(n[0]-goal[0]) + abs(n[1]-goal[1]))
        visited.add(pos)
        move = "Move to"
    else:
        pos = stack.pop()
        move = "Backtrack to"
    step += 1
    print("Step", step, ":", move, pos)

print("\nGoal reached at", pos)
print("Cells sensed:", len(known), "of", N * N)
