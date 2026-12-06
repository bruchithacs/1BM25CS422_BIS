import random
# Computer network with link costs
graph = {
    'A': {'B': 2, 'C': 10},
    'B': {'A': 2, 'C': 2, 'D': 3},
    'C': {'A': 10, 'B': 2, 'D': 2},
    'D': {'B': 3, 'C': 2}
}
# ACO parameters
NUM_ANTS = 20
ITERATIONS = 100
ALPHA = 1.0
BETA = 2.0
RHO = 0.5
Q = 100
SOURCE = 'A'
DESTINATION = 'C'
random.seed(42)
# Initialize pheromone values
pheromone = {}
for node in graph:
    for neighbor in graph[node]:
        edge = tuple(sorted((node, neighbor)))
        pheromone[edge] = 1.0
# Calculate path cost
def path_cost(path):
    cost = 0
    for i in range(len(path) - 1):
        cost += graph[path[i]][path[i + 1]]
    return cost
# Select next node using probability
def select_next(current, visited):
    candidates = [
        node for node in graph[current]
        if node not in visited
    ]
    if not candidates:
        return None
    probabilities = []
    for node in candidates:
        edge = tuple(sorted((current, node)))
        tau = pheromone[edge] ** ALPHA
        eta = (1 / graph[current][node]) ** BETA
        probabilities.append(tau * eta)
    total = sum(probabilities)
    probabilities = [
        p / total for p in probabilities
    ]
    return random.choices(
        candidates,
        weights=probabilities,
        k=1
    )[0]
# Construct path for each ant
def construct_path():
    path = [SOURCE]
    visited = {SOURCE}
    current = SOURCE
    while current != DESTINATION:
        next_node = select_next(current, visited)
        if next_node is None:
            return None
        path.append(next_node)
        visited.add(next_node)
        current = next_node
    return path
# Ant Colony Optimization
best_path = None
best_cost = float('inf')
for iteration in range(ITERATIONS):
    ant_paths = []
    # Each ant constructs a path
    for ant in range(NUM_ANTS):
        path = construct_path()
        if path is not None:
            cost = path_cost(path)
            ant_paths.append((path, cost))
            if cost < best_cost:
                best_cost = cost
                best_path = path[:]
    # Pheromone evaporation
    for edge in pheromone:
        pheromone[edge] *= (1 - RHO)
    # Pheromone update
    for path, cost in ant_paths:
        deposit = Q / cost
        for i in range(len(path) - 1):
            edge = tuple(sorted(
                (path[i], path[i + 1])
            ))
            pheromone[edge] += deposit
# Display best path
print("Best Path:", " -> ".join(best_path))
print("Minimum Path Cost:", best_cost)

