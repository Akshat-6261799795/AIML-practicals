# Exp-24:-
# Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree


# Alpha-Beta Pruning Algorithm

tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [3, 5],
    'E': [6, 9],
    'F': [1, 2],
    'G': [0, -1]
}

def minimax(node, maximizing):
    if isinstance(node, int):
        return node

    values = [minimax(child, not maximizing) for child in tree[node]]

    if maximizing:
        return max(values)
    else:
        return min(values)

def alphabeta(node, alpha, beta, maximizing):
    global count
    count += 1

    if isinstance(node, int):
        return node

    if maximizing:
        best = -1000

        for child in tree[node]:
            value = alphabeta(child, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                break

        return best

    else:
        best = 1000

        for child in tree[node]:
            value = alphabeta(child, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                break

        return best


# Min-Max Search
print("--- Min-Max Search ---")
result = minimax('A', True)
print("Best Value:", result)

# Alpha-Beta Pruning Search
count = 0
print("\n--- Alpha-Beta Pruning ---")
result = alphabeta('A', -1000, 1000, True)
print("Best Value:", result)
print("Nodes Visited:", count)


# Sample Output 1:
# --- Min-Max Search ---
# Best Value: 3
#
# --- Alpha-Beta Pruning ---
# Best Value: 3
# Nodes Visited: 9


# Sample Output 2:
# --- Min-Max Search ---
# Best Value: 3
#
# --- Alpha-Beta Pruning ---
# Best Value: 3
# Nodes Visited: 9


# Sample Output 3:
# --- Min-Max Search ---
# Best Value: 3
#
# --- Alpha-Beta Pruning ---
# Best Value: 3
# Nodes Visited: 9
