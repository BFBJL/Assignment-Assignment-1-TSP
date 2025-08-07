import random
from population import Population
from selection import tournament_selection, elitism
from crossover import order_crossover
from mutation import swap_mutation
from individual import Individual

def run_ea(tsp, population_size=100, generations=1000,
           crossover_rate=0.9, mutation_rate=0.2,
           selection_method="tournament",
           crossover_method="order", mutation_method="swap",
           elite_size=1):
    
    pop = Population(tsp, population_size)
    best_overall = pop.get_best().copy()

    for gen in range(generations):
        new_population = elitism(pop.individuals, elite_size)

        while len(new_population) < population_size:
            
            if selection_method == "tournament":
                p1 = tournament_selection(pop.individuals)
                p2 = tournament_selection(pop.individuals)
            else:
                raise NotImplementedError()

            
            if random.random() < crossover_rate:
                if crossover_method == "order":
                    child_tour = order_crossover(p1.tour, p2.tour)
                else:
                    raise NotImplementedError()
            else:
                child_tour = p1.tour[:]

            # 变异
            if random.random() < mutation_rate:
                if mutation_method == "swap":
                    child_tour = swap_mutation(child_tour)
                else:
                    raise NotImplementedError()

            child = Individual(tsp, child_tour)
            new_population.append(child)

        pop.individuals = new_population
        current_best = pop.get_best()
        if current_best.fitness < best_overall.fitness:
            best_overall = current_best.copy()

    return best_overall