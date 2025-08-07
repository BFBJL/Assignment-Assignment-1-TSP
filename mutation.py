import random
from copy import deepcopy

def insert_mutation(tour):
    tour = deepcopy(tour)
    i, j = random.sample(range(len(tour)), 2)
    city = tour.pop(i)
    tour.insert(j, city)
    return tour

def swap_mutation(tour):
    tour = deepcopy(tour)
    i, j = random.sample(range(len(tour)), 2)
    tour[i], tour[j] = tour[j], tour[i]
    return tour

def inversion_mutation(tour):
    tour = deepcopy(tour)
    i, j = sorted(random.sample(range(len(tour)), 2))
    tour[i:j] = reversed(tour[i:j])
    return tour