from tsp import TSP
from local_search import jump, exchange, two_opt, tour_length
import random

tsp = TSP("eil51.tsp")
n = tsp.dimension

init_tour = list(range(n))
random.shuffle(init_tour)
print("Initial length:", tour_length(init_tour, tsp))

improved = jump(init_tour, tsp)
print("Jump:", tour_length(improved, tsp))

improved = exchange(init_tour, tsp)
print("Exchange:", tour_length(improved, tsp))

improved = two_opt(init_tour, tsp)
print("2-opt:", tour_length(improved, tsp))