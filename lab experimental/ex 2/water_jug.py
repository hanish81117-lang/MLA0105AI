# Q2: Water Jug Problem using State-Space Search (BFS)
from collections import deque

A, B, GOAL = 4, 3, 2   # jug sizes and target (litres)

def successors(x, y):
    ab = min(x, B - y)   # amount poured A -> B
    ba = min(y, A - x)   # amount poured B -> A
    return [
        ((A, y), "Fill jug A"),
        ((x, B), "Fill jug B"),
        ((0, y), "Empty jug A"),
        ((x, 0), "Empty jug B"),
        ((x - ab, y + ab), "Pour A into B"),
        ((x + ba, y - ba), "Pour B into A"),
    ]

def bfs():
    start = (0, 0)
    queue = deque([(start, [("Start", start)])])
    visited = {start}
    while queue:
        (x, y), path = queue.popleft()
        if x == GOAL:
            return path, len(visited)
        for state, action in successors(x, y):
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [(action, state)]))
    return None, len(visited)

path, count = bfs()
print("Jug A =", A, "L, Jug B =", B, "L")
print("Goal:", GOAL, "litres in jug A\n")
for step, (action, state) in enumerate(path):
    print("Step", step, ":", action.ljust(14), state)
print("\nGoal reached in", len(path) - 1, "steps")
print("States visited:", count)
