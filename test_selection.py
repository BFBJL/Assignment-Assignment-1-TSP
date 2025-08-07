from tsp import TSP
from population import Population
from selection import fitness_proportional, tournament_selection, elitism

tsp = TSP("eil51.tsp")
pop = Population(tsp, 10)

fit = fitness_proportional(pop.individuals)
print("Roulette:", fit.fitness)

tourn = tournament_selection(pop.individuals, k=3)
print("Tournament:", tourn.fitness)

elite = elitism(pop.individuals, n=2)
for i, e in enumerate(elite):
    print(f"Elite {i}: {e.fitness}")