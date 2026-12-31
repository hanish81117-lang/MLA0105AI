# Ex 10: A* Search, f(n) = g(n) + h(n)
import heapq

graph = {
    "A": {"B": 2, "C": 4},
    "B": {"C": 1, "D": 7},
    "C": {"E": 3},
    "D": {"G": 1},
    "E": {"D": 2, "G": 5},
    "G": {},
}
h = {"A": 7, "B": 6, "C": 5, "D": 1, "E": 3, "G": 0}

def astar(start, goal):
    queue = [(h[start], 0, start, [start])]
    best = {start: 0}
    while queue:
        f, g, node, path = heapq.heappop(queue)
        if g > best[node]:
            continue
        print("Expand", node, " g =", g,
              " h =", h[node], " f =", f)
        if node == goal:
            return path, g
        for nxt, d in graph[node].items():
            new = g + d
            if new < best.get(nxt, float("inf")):
                best[nxt] = new
                heapq.heappush(queue,
                    (new + h[nxt], new, nxt, path + [nxt]))

path, cost = astar("A", "G")
print("\nOptimal route:", " -> ".join(path))
print("Total cost:", cost)
