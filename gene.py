import random

# Item data: Name, Weight, Profit
items = [
    ("Laptop", 4, 80),
    ("Phone", 3, 60),
    ("Book", 2, 30),
    ("Headphones", 1, 20),
    ("Camera", 5, 70)
]

CAPACITY = 10

# GEA parameters
POPULATION_SIZE = 30
GENERATIONS = 100
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.1

random.seed(42)

# Gene Expression
def gene_expression(genes):
    return [1 if gene >= 5 else 0 for gene in genes]


# Fitness calculation
def fitness(genes):
    chromosome = gene_expression(genes)

    weight = sum(
        chromosome[i] * items[i][1]
        for i in range(len(items))
    )

    profit = sum(
        chromosome[i] * items[i][2]
        for i in range(len(items))
    )

    if weight <= CAPACITY:
        return profit

    return 0


# Initialize population
def create_population():
    return [
        [random.randint(0, 9) for _ in items]
        for _ in range(POPULATION_SIZE)
    ]


# Selection
def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)


# Crossover
def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, len(items) - 1)

        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]

        return child1, child2

    return parent1[:], parent2[:]


# Mutation
def mutation(genes):
    for i in range(len(genes)):
        if random.random() < MUTATION_RATE:
            genes[i] = random.randint(0, 9)

    return genes


# Gene Expression Algorithm
def gene_expression_algorithm():

    population = create_population()
    best = max(population, key=fitness)

    for generation in range(GENERATIONS):

        new_population = [best[:]]

        while len(new_population) < POPULATION_SIZE:

            parent1 = selection(population)
            parent2 = selection(population)

            child1, child2 = crossover(parent1, parent2)

            child1 = mutation(child1)
            child2 = mutation(child2)

            new_population.append(child1)

            if len(new_population) < POPULATION_SIZE:
                new_population.append(child2)

        population = new_population

        current_best = max(population, key=fitness)

        if fitness(current_best) > fitness(best):
            best = current_best[:]

    return gene_expression(best)


# Display result
best_solution = gene_expression_algorithm()

selected_items = [
    items[i][0]
    for i in range(len(items))
    if best_solution[i] == 1
]

total_weight = sum(
    best_solution[i] * items[i][1]
    for i in range(len(items))
)

total_profit = sum(
    best_solution[i] * items[i][2]
    for i in range(len(items))
)

print("Best Chromosome:", best_solution)
print("Selected Items:", selected_items)
print("Total Weight:", total_weight, "kg")
print("Maximum Profit:", total_profit)
