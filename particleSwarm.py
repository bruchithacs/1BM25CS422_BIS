import random

# Process details
processes = ["P1", "P2", "P3", "P4", "P5"]
burst_time = [6, 2, 8, 3, 4]

# PSO parameters
NUM_PARTICLES = 40
ITERATIONS = 200
W = 0.7
C1 = 1.5
C2 = 1.5

random.seed(42)

n = len(processes)

# Convert particle position into scheduling order
def get_sequence(position):
    return sorted(range(n), key=lambda i: (position[i], i))


# Calculate average waiting time
def fitness(position):
    sequence = get_sequence(position)

    current_time = 0
    total_waiting = 0

    for i in sequence:
        total_waiting += current_time
        current_time += burst_time[i]

    return total_waiting / n


# Initialize particles
positions = [
    [random.random() for _ in range(n)]
    for _ in range(NUM_PARTICLES)
]

velocities = [
    [random.uniform(-0.1, 0.1) for _ in range(n)]
    for _ in range(NUM_PARTICLES)
]

# Initialize personal best
pbest = [p[:] for p in positions]
pbest_fitness = [fitness(p) for p in positions]

# Initialize global best
best_index = min(
    range(NUM_PARTICLES),
    key=lambda i: pbest_fitness[i]
)

gbest = pbest[best_index][:]
gbest_fitness = pbest_fitness[best_index]

# PSO iterations
for iteration in range(ITERATIONS):

    for i in range(NUM_PARTICLES):

        for j in range(n):

            r1 = random.random()
            r2 = random.random()

            # Update velocity
            velocities[i][j] = (
                W * velocities[i][j]
                + C1 * r1 * (pbest[i][j] - positions[i][j])
                + C2 * r2 * (gbest[j] - positions[i][j])
            )

            # Update position
            positions[i][j] += velocities[i][j]

            positions[i][j] = max(
                0, min(1, positions[i][j])
            )

        # Evaluate new fitness
        current_fitness = fitness(positions[i])

        # Update personal best
        if current_fitness < pbest_fitness[i]:

            pbest[i] = positions[i][:]
            pbest_fitness[i] = current_fitness

            # Update global best
            if current_fitness < gbest_fitness:

                gbest = pbest[i][:]
                gbest_fitness = current_fitness


# Display final scheduling sequence
best_sequence = get_sequence(gbest)

print("Global Best Position:", gbest)
print("Optimized Process Order:")

current_time = 0
total_waiting = 0

for i in best_sequence:

    print(
        processes[i],
        "Waiting Time:",
        current_time
    )

    total_waiting += current_time
    current_time += burst_time[i]

print("Global Best Fitness:", gbest_fitness)
print("Average Waiting Time:", total_waiting / n)
