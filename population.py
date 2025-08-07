from individual import Individual

class Population:
    def __init__(self, tsp, size):
        self.individuals = [Individual(tsp) for _ in range(size)]

    def get_best(self):
        return min(self.individuals, key=lambda ind: ind.fitness)

    def evaluate_all(self):
        for ind in self.individuals:
            ind.fitness = ind.evaluate()