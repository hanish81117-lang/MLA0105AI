# Ex 8: Uniform Cost Search - minimum cost route
import heapq

roads = {   # distances in km
    "Chennai":    {"Vellore": 140, "Villupuram": 165},
    "Vellore":    {"Chennai": 140, "Salem": 200},
    "Villupuram": {"Chennai": 165, "Salem": 180,
                   "Trichy": 170},
    "Salem":      {"Vellore": 200, "Villupuram": 180,
                   "Madurai": 235},
    "Trichy":     {"Villupuram": 170, "Madurai": 135},
    "Madurai":    {"Salem": 235, "Trichy": 135},
}

def ucs(start, goal):
    queue = [(0, start, [start])]
    done = set()
    while queue:
        cost, city, path = heapq.heappop(queue)
        if city in done:
            continue
        done.add(city)
        print("Expand", city.ljust(11), "cost =", cost)
        if city == goal:
            return path, cost
        for nxt, d in roads[city].items():
            if nxt not in done:
                heapq.heappush(queue,
                               (cost + d, nxt, path + [nxt]))

path, cost = ucs("Chennai", "Madurai")
print("\nRoute:", " -> ".join(path))
print("Total cost:", cost, "km")
