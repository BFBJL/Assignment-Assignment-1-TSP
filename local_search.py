def tour_length(tour, tsp):
    total = 0
    for i in range(len(tour)):
        total += tsp.get_distance(tour[i], tour[(i + 1) % len(tour)])
    return total
import random
from copy import deepcopy

def jump(tour, tsp):
    best = deepcopy(tour)
    best_length = tour_length(best, tsp)
    for i in range(len(tour)):
        for j in range(len(tour)):
            if i == j:
                continue
            new_tour = deepcopy(tour)
            city = new_tour.pop(i)
            new_tour.insert(j, city)
            new_len = tour_length(new_tour, tsp)
            if new_len < best_length:
                best = new_tour
                best_length = new_len
    return best
def exchange(tour, tsp):
    best = deepcopy(tour)
    best_length = tour_length(best, tsp)
    for i in range(len(tour)):
        for j in range(i + 1, len(tour)):
            new_tour = deepcopy(tour)
            new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
            new_len = tour_length(new_tour, tsp)
            if new_len < best_length:
                best = new_tour
                best_length = new_len
    return best
def two_opt(tour, tsp):
    best = deepcopy(tour)
    best_length = tour_length(best, tsp)
    for i in range(len(tour)):
        for j in range(i + 2, len(tour)):
            new_tour = deepcopy(tour)
            new_tour[i:j] = reversed(new_tour[i:j])
            new_len = tour_length(new_tour, tsp)
            if new_len < best_length:
                best = new_tour
                best_length = new_len
    return best
