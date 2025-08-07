from tsp import TSP
from evolutionary_algorithm import run_ea
from inverover import inver_over
import os
import numpy as np

def run_ea_experiment(tsp_file):
    tsp = TSP(tsp_file)
    results = []
    for _ in range(30):
        best = run_ea(tsp, population_size=50, generations=2000)
        results.append(best.fitness)
    avg = np.mean(results)
    std = np.std(results)
    os.makedirs("results", exist_ok=True)
    with open("results/your_EA.txt", "w") as f:
        f.write(f"{tsp_file}: avg={avg:.2f}, std={std:.2f}\n")
    print(f"[EA DONE] {tsp_file} avg={avg:.2f}, std={std:.2f}")

def run_inverover_experiment(tsp_file):
    tsp = TSP(tsp_file)
    results = []
    for _ in range(30):
        best = inver_over(tsp, population_size=20, generations=500) 
        results.append(best.fitness)
    avg = np.mean(results)
    std = np.std(results)
    os.makedirs("results", exist_ok=True)
    with open("results/inverover.txt", "w") as f:
        f.write(f"{tsp_file}: avg={avg:.2f}, std={std:.2f}\n")
    print(f"[Inver-over DONE] {tsp_file} avg={avg:.2f}, std={std:.2f}")

if __name__ == "__main__":
    tsp_filename = "kroA100.tsp" 
    run_ea_experiment(tsp_filename)
    run_inverover_experiment(tsp_filename)
