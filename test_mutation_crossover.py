from individual import Individual
from tsp import TSP
from mutation import insert_mutation, swap_mutation, inversion_mutation
from crossover import order_crossover, pmx_crossover, cycle_crossover, edge_recombination

tsp = TSP("eil51.tsp")
ind = Individual(tsp)

print("Original:", ind.tour)
print("Insert:", insert_mutation(ind.tour))
print("Swap:", swap_mutation(ind.tour))
print("Inversion:", inversion_mutation(ind.tour))

print("OX:", order_crossover(ind.tour, ind.tour[::-1]))
print("PMX:", pmx_crossover(ind.tour, ind.tour[::-1]))
print("CX:", cycle_crossover(ind.tour, ind.tour[::-1]))
print("Edge:", edge_recombination(ind.tour, ind.tour[::-1]))