# Ex 5: BFS - shortest path in an unweighted road network
from collections import deque

roads = {
    "Chennai":    ["Kanchipuram", "Tiruvallur", "Chengalpattu"],
    "Kanchipuram": ["Chennai", "Vellore"],
    "Tiruvallur": ["Chennai", "Tirupati"],
    "Chengalpattu": ["Chennai", "Villupuram"],
    "Vellore":    ["Kanchipuram", "Salem"],
    "Tirupati":   ["Tiruvallur"],
    "Villupuram": ["Chengalpattu", "Salem", "Trichy"],
    "Salem":      ["Vellore", "Villupuram"],
    "Trichy":     ["Villupuram"],
}

def bfs(start, goal):
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        city = path[-1]
        print("Exploring:", city)
        if city == goal:
            return path
        for nxt in roads[city]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(path + [nxt])

path = bfs("Chennai", "Salem")
print("\nShortest path:", " -> ".join(path))
print("Number of roads:", len(path) - 1)
