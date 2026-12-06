# Parallel Cellular Algorithm
# Application: Image Noise Removal
# Noisy black and white image
# 0 = Black, 1 = White
image = [
    [0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 0],
    [0, 1, 0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0, 1, 0],
    [0, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0]
]
ITERATIONS = 2
# Display image
def display_image(grid):
    for row in grid:
        print(" ".join(map(str, row)))
# Calculate fitness based on neighbour agreement
def fitness(grid):
    agreement = 0
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):
            neighbors = [
                grid[x][y]
                for x in range(i - 1, i + 2)
                for y in range(j - 1, j + 2)
                if (x, y) != (i, j)
            ]
            agreement += sum(
                value == grid[i][j]
                for value in neighbors
            )
    return agreement
# Update cell states
def update_cells(grid):
    rows = len(grid)
    cols = len(grid[0])
    # Copy original grid
    new_grid = [row[:] for row in grid]
    for i in range(1, rows - 1):
        for j in range(1, cols - 1):
            neighbors = [
                grid[x][y]
                for x in range(i - 1, i + 2)
                for y in range(j - 1, j + 2)
                if (x, y) != (i, j)
            ]
            zeros = neighbors.count(0)
            ones = neighbors.count(1)
            # Majority rule
            if ones > zeros:
                new_grid[i][j] = 1
            elif zeros > ones:
                new_grid[i][j] = 0
            else:
                new_grid[i][j] = grid[i][j]
    return new_grid
# Main program
print("Original Noisy Image:")
display_image(image)
print("\nInitial Fitness:", fitness(image))
for iteration in range(ITERATIONS):
    image = update_cells(image)
    print("\nAfter Iteration", iteration + 1)
    display_image(image)
# Final result
print("\nNoise Reduced Image:")
display_image(image)
print("\nFinal Fitness:", fitness(image))

