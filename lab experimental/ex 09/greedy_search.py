# Ex 9: Greedy Best-First Search using estimated distance
import heapq

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "G"],
    "F": ["C", "G"],
    "G": ["E", "F"],
}
# h(n) = estimated distance from n to goal G
h = {"A": 10, "B": 7, "C": 6, "D": 8,
     "E": 4, "F": 2, "G": 0}

def greedy(start, goal):
    queue = [(h[start], start, [start])]
    visited = {start}
    while queue:
        est, node, path = heapq.heappop(queue)
        print("Visit", node, " h =", est)
        if node == goal:
            return path
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                heapq.heappush(queue,
                               (h[nxt], nxt, path + [nxt]))

path = greedy("A", "G")
print("\nRoute found:", " -> ".join(path))
