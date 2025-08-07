import random

# 1. Fitness-Proportional Selection (a.k.a. roulette wheel)
def fitness_proportional(population):
    total_fitness = sum(1.0 / ind.fitness for ind in population)
    pick = random.uniform(0, total_fitness)
    current = 0
    for ind in population:
        current += 1.0 / ind.fitness
        if current > pick:
            return ind.copy()
    return population[-1].copy()  # fallback

# 2. Tournament Selection
def tournament_selection(population, k=3):
    selected = random.sample(population, k)
    best = min(selected, key=lambda ind: ind.fitness)
    return best.copy()

# 3. Elitism (returns top-N individuals)
def elitism(population, n=1):
    sorted_pop = sorted(population, key=lambda ind: ind.fitness)
    return [ind.copy() for ind in sorted_pop[:n]]