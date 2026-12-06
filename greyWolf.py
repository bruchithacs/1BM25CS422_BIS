import random

# Objective function
def fitness(x):
    return (x - 50) ** 2


# GWO parameters
NUM_WOLVES = 20
MAX_ITERATIONS = 100

LOWER_BOUND = 0
UPPER_BOUND = 100

random.seed(42)

# Initialize wolf positions
wolves = [
    random.uniform(LOWER_BOUND, UPPER_BOUND)
    for _ in range(NUM_WOLVES)
]

# Grey Wolf Optimization
for iteration in range(MAX_ITERATIONS):

    # Sort wolves based on fitness
    wolves.sort(key=fitness)

    # Identify alpha, beta and delta wolves
    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    # Decrease control parameter
    a = 2 - (2 * iteration / MAX_ITERATIONS)

    new_wolves = []

    for wolf in wolves:

        positions = []

        # Update position using alpha, beta and delta
        for leader in [alpha, beta, delta]:

            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - wolf)

            X = leader - A * D

            positions.append(X)

        # Calculate new position
        new_position = sum(positions) / 3

        # Keep position within search range
        new_position = max(
            LOWER_BOUND,
            min(UPPER_BOUND, new_position)
        )

        new_wolves.append(new_position)

    wolves = new_wolves


# Find the best wolf
best_wolf = min(wolves, key=fitness)

# Display result
print("Best Irrigation Amount:", round(best_wolf, 4), "mm")
print("Minimum Fitness Value:", round(fitness(best_wolf), 6))
