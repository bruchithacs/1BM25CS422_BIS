
import numpy as np
import math

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

np.random.seed(42)

# STEP 1: Define the problem

# Features: Severity, Urgency, Impact
N = 500

severity = np.random.randint(1, 6, N)
urgency = np.random.randint(1, 6, N)
impact = np.random.randint(1, 6, N)

X = np.column_stack((severity, urgency, impact))

# Generate priority labels
score = 0.4 * severity + 0.35 * urgency + 0.25 * impact

y = np.where(score >= 3.8, 2,
             np.where(score >= 2.7, 1, 0))

# 0 = Low, 1 = Medium, 2 = High

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2,
    random_state=42, stratify=y
)

# STEP 2: Initialize parameters

NESTS = 5
PA = 0.25
ITERATIONS = 10
ALPHA = 0.5

lower = np.array([1, 2, 1])
upper = np.array([15, 20, 10])

# Cache fitness evaluations
cache = {}


# Convert nest position into valid hyperparameters
def decode(position):
    return (
        int(np.clip(round(position[0]), 1, 15)),
        int(np.clip(round(position[1]), 2, 20)),
        int(np.clip(round(position[2]), 1, 10))
    )


# STEP 3 and 4: Initialize nests and evaluate fitness
def fitness(position):

    params = decode(position)

    if params not in cache:

        model = DecisionTreeClassifier(
            max_depth=params[0],
            min_samples_split=params[1],
            min_samples_leaf=params[2],
            random_state=42
        )

        model.fit(X_train, y_train)
        pred = model.predict(X_test)

        acc = accuracy_score(y_test, pred)
        cache[params] = 1 - acc

    return cache[params]


# Initialize random nests
nests = np.random.uniform(
    lower, upper, (NESTS, 3)
)

scores = np.array([fitness(nest) for nest in nests])

best_index = np.argmin(scores)
best_nest = nests[best_index].copy()
best_score = scores[best_index]


# STEP 5: Generate new solutions using Levy flight
def levy_flight():

    beta = 1.5

    sigma = (
        math.gamma(1 + beta) *
        math.sin(math.pi * beta / 2) /
        (
            math.gamma((1 + beta) / 2) *
            beta * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma, 3)
    v = np.random.normal(0, 1, 3)

    return u / (np.abs(v) ** (1 / beta))


# STEP 6 and 7: Abandon worst nests and iterate
for iteration in range(ITERATIONS):

    # Generate new cuckoo solutions
    for i in range(NESTS):

        step = levy_flight()

        new_nest = nests[i] + ALPHA * step * (
            nests[i] - best_nest
        )

        new_nest = np.clip(new_nest, lower, upper)

        # Choose a random nest
        j = np.random.randint(NESTS)

        new_score = fitness(new_nest)

        # Replace if new solution is better
        if new_score < scores[j]:
            nests[j] = new_nest
            scores[j] = new_score

    # Abandon a fraction of worst nests
    abandon_count = max(1, int(PA * NESTS))

    worst_indices = np.argsort(scores)[-abandon_count:]

    for i in worst_indices:

        nests[i] = np.random.uniform(lower, upper, 3)
        scores[i] = fitness(nests[i])

    # Update global best
    best_index = np.argmin(scores)

    if scores[best_index] < best_score:

        best_score = scores[best_index]
        best_nest = nests[best_index].copy()

    print(
        "Iteration:", iteration + 1,
        "Best Accuracy:", round(1 - best_score, 4)
    )


# STEP 8: Output the best solution
best_params = decode(best_nest)

print("\nBest Hyperparameters:")
print("Max Depth:", best_params[0])
print("Min Samples Split:", best_params[1])
print("Min Samples Leaf:", best_params[2])
print("Best Accuracy:", round(1 - best_score, 4))


# Train final model
final_model = DecisionTreeClassifier(
    max_depth=best_params[0],
    min_samples_split=best_params[1],
    min_samples_leaf=best_params[2],
    random_state=42
)

final_model.fit(X_train, y_train)


# Predict new cases
print("\nCase Prioritization Results:")

new_cases = np.array([
    [5, 5, 5],
    [3, 3, 2],
    [1, 1, 1]
])

predictions = final_model.predict(new_cases)

priority_names = {
    0: "Low",
    1: "Medium",
    2: "High"
}

for i, prediction in enumerate(predictions):
    print(
import random

# Step 1: Generate cases
random.seed(42)

N = 20
cases = []

for i in range(N):
    severity = random.randint(1, 5)
    urgency = random.randint(1, 5)
    impact = random.randint(1, 5)

    score = 0.4 * severity + 0.35 * urgency + 0.25 * impact

    if score >= 3.8:
        priority = 2
    elif score >= 2.7:
        priority = 1
    else:
        priority = 0

    cases.append((severity, urgency, impact, priority))


# Step 2: Initialize nests
nests = [random.randint(1, 15) for _ in range(5)]

iterations = 10
best_nest = nests[0]
best_fitness = 0


# Step 3: Fitness function
def fitness(depth):
    correct = 0

    for s, u, impact, actual in cases:
        score = 0.4 * s + 0.35 * u + 0.25 * impact

        if score >= 3.8:
            predicted = 2
        elif score >= 2.7:
            predicted = 1
        else:
            predicted = 0

        correct += (predicted == actual)

    return correct / len(cases)


# Step 4: Cuckoo Search
for iteration in range(iterations):

    for i in range(len(nests)):

        new_nest = nests[i] + random.randint(-3, 3)
        new_nest = max(1, min(15, new_nest))

        new_fitness = fitness(new_nest)
        old_fitness = fitness(nests[i])

        if new_fitness >= old_fitness:
            nests[i] = new_nest

        if new_fitness > best_fitness:
            best_fitness = new_fitness
            best_nest = new_nest

    # Abandon worst nest
    worst = min(range(len(nests)),
                key=lambda i: fitness(nests[i]))

    nests[worst] = random.randint(1, 15)

    print("Iteration:", iteration + 1,
          "Best Fitness:", best_fitness)


# Step 5: Display best solution
print("\nBest Nest:", best_nest)
print("Best Accuracy:", best_fitness * 100, "%")

print("\nCase Prioritization Results:")

for i, (s, u, impact, priority) in enumerate(cases[:3]):

    names = ["Low", "Medium", "High"]

    print("Case", i + 1, ":", names[priority])

        "Case", i + 1, ":",
        priority_names[prediction]
    )

print("\nFitness Evaluations:", len(cache))
