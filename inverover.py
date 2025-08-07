import random
from individual import Individual
from copy import deepcopy

def inver_over(tsp, population_size=50, generations=20000, p=0.02):
    population = [Individual(tsp) for _ in range(population_size)]
    best = min(population, key=lambda ind: ind.fitness).copy()

    for _ in range(generations):
        new_population = []
        for ind in population:
            new_tour = ind.tour[:]
            i = 0
            max_attempts = len(new_tour) * 2
            attempts = 0

            while i < len(new_tour) and attempts < max_attempts:
                attempts += 1
                c = new_tour[i]

                if random.random() < p:
                    candidates = [city for city in new_tour if city != c]
                    if not candidates:
                        i += 1
                        continue
                    c_prime = random.choice(candidates)
                else:
                    other = random.choice(population)
                    if c not in other.tour:
                        i += 1
                        continue
                    idx = other.tour.index(c)
                    c_prime = other.tour[(idx + 1) % len(new_tour)]

                if c_prime not in new_tour:
                    i += 1
                    continue

                idx_c = new_tour.index(c)
                idx_c_prime = new_tour.index(c_prime)

                if (idx_c + 1) % len(new_tour) != idx_c_prime:
                    i1, i2 = sorted([idx_c, idx_c_prime])
                    new_tour[i1:i2+1] = reversed(new_tour[i1:i2+1])
                    i = 0  
                else:
                    i += 1

            new_ind = Individual(tsp, new_tour)
            new_population.append(new_ind)
            if new_ind.fitness < best.fitness:
                best = new_ind.copy()

        population = new_population

    return best


