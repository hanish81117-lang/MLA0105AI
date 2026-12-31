# Ex 11: Compare BFS, DFS, UCS, Greedy and A*
import heapq

graph = {
    "A": {"B": 4, "C": 2},
    "B": {"D": 5},
    "C": {"B": 1, "E": 8},
    "D": {"G": 3},
    "E": {"G": 2},
    "G": {},
}
h = {"A": 9, "B": 7, "C": 8, "D": 3, "E": 2, "G": 0}

def search(method):
    frontier = [(0, 0, "A", ["A"])]
    seen, order, count = set(), 0, 0
    while frontier:
        if method == "BFS":
            _, g, node, path = frontier.pop(0)
        elif method == "DFS":
            _, g, node, path = frontier.pop()
        else:
            _, g, node, path = heapq.heappop(frontier)
        if node in seen:
            continue
        seen.add(node)
        count += 1
        if node == "G":
            return path, g, count
        for nxt, d in graph[node].items():
            order = {"UCS": g + d, "Greedy": h[nxt],
                     "A*": g + d + h[nxt]}.get(method, 0)
            item = (order, g + d, nxt, path + [nxt])
            if method in ("BFS", "DFS"):
                frontier.append(item)
            else:
                heapq.heappush(frontier, item)

print("Method  Cost  Expanded  Path")
for m in ["BFS", "DFS", "UCS", "Greedy", "A*"]:
    path, cost, n = search(m)
    print(m.ljust(7), str(cost).ljust(5),
          str(n).ljust(9), "-".join(path))
