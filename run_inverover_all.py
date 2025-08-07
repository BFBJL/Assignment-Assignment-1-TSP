from tsp import TSP
from inverover import inver_over
import numpy as np
import os

instances = ["eil51.tsp", "eil76.tsp", "eil101.tsp"]  
os.makedirs("results", exist_ok=True)

with open("results/inverover.txt", "w") as f:
    for filename in instances:
        tsp = TSP(filename)
        results = []
        for _ in range(30):
            best = inver_over(tsp)
            results.append(best.fitness)
        avg = np.mean(results)
        std = np.std(results)
        f.write(f"{filename}: avg={avg:.2f}, std={std:.2f}\n")
        print(f"{filename}: avg={avg:.2f}, std={std:.2f}")