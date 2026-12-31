# Ex 15: Alpha-Beta Pruning on a game tree
tree = [[[3, 5], [6, 9]],
        [[1, 2], [0, -1]]]
checked = []
pruned = 0

def alphabeta(node, alpha, beta, is_max):
    global pruned
    if isinstance(node, int):
        checked.append(node)
        return node
    best = float("-inf") if is_max else float("inf")
    for i, child in enumerate(node):
        val = alphabeta(child, alpha, beta, not is_max)
        if is_max:
            best = max(best, val)
            alpha = max(alpha, best)
        else:
            best = min(best, val)
            beta = min(beta, best)
        if beta <= alpha:
            left = len(node) - i - 1
            if left:
                pruned += left
                print("Prune: alpha =", alpha,
                      " beta =", beta)
            break
    return best

print("Game tree:", tree)
result = alphabeta(tree, float("-inf"), float("inf"), True)
print("\nOptimal value:", result)
print("Leaves checked:", checked)
print("Leaves checked count:", len(checked), "of 8")
print("Branches pruned:", pruned)
