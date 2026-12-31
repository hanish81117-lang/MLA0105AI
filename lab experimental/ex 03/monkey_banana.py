# Q3: Monkey and Banana Problem
from collections import deque
# state = (monkey, box, on_box, has_banana)
START = ("door", "window", False, False)
PLACES = ["door", "window", "middle"]  # bananas: middle

def moves(state):
    monkey, box, on_box, has = state
    result = []
    if not on_box:
        for p in PLACES:
            if p != monkey:
                result.append(("Walk to " + p,
                               (p, box, False, has)))
                if monkey == box:
                    result.append(("Push box to " + p,
                                   (p, p, False, has)))
        if monkey == box:
            result.append(("Climb onto box", (monkey, box, True, has)))
    elif box == "middle" and not has:
        result.append(("Grab bananas", (monkey, box, True, True)))
    return result

def solve():
    queue = deque([(START, [])])
    visited = {START}
    while queue:
        state, plan = queue.popleft()
        if state[3]:
            return plan
        for action, new in moves(state):
            if new not in visited:
                visited.add(new)
                queue.append((new, plan + [(action, new)]))

print("Initial state:", START, "\n")
for i, (action, state) in enumerate(solve(), 1):
    print("Step", i, ":", action)
    print("   State:", state)
print("\nMonkey has got the bananas!")
