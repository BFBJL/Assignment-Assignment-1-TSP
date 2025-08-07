from tsp import TSP
from population import Population

tsp = TSP("eil51.tsp")
pop = Population(tsp, size=10)

for i, ind in enumerate(pop.individuals):
    print(f"Tour {i}: Length = {ind.fitness}")

best = pop.get_best()
print("Best length:", best.fitness)