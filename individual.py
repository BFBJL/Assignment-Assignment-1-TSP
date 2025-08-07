import random
from local_search import tour_length

class Individual:
    def __init__(self, tsp, tour=None):
        self.tsp = tsp
        self.n = tsp.dimension
        if tour:
            self.tour = tour[:]  
        else:
            self.tour = list(range(self.n))
            random.shuffle(self.tour)
        self.fitness = self.evaluate()

    def evaluate(self):
        return tour_length(self.tour, self.tsp)

    def copy(self):
        return Individual(self.tsp, self.tour)