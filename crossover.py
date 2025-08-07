import random
from copy import deepcopy

# Order Crossover (OX)
def order_crossover(p1, p2):
    n = len(p1)
    i, j = sorted(random.sample(range(n), 2))
    middle = p1[i:j]
    remaining = [x for x in p2 if x not in middle]
    child = remaining[:i] + middle + remaining[i:]
    return child

# Partially Matched Crossover (PMX)
def pmx_crossover(p1, p2):
    size = len(p1)
    i, j = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[i:j] = p1[i:j]

    for k in range(i, j):
        if p2[k] not in child:
            v = p2[k]
            pos = k
            while child[pos] is not None:
                pos = p2.index(p1[pos])
            child[pos] = v

    for k in range(size):
        if child[k] is None:
            child[k] = p2[k]
    return child

# Cycle Crossover (CX)
def cycle_crossover(p1, p2):
    size = len(p1)
    child = [None]*size
    index = 0
    while child[index] is None:
        start = index
        val = p1[index]
        while True:
            child[index] = p1[index]
            index = p1.index(p2[index])
            if index == start:
                break
        for i in range(size):
            if child[i] is None:
                child[i] = p2[i]
    return child

# Edge Recombination
def edge_recombination(p1, p2):
    from collections import defaultdict
    edges = defaultdict(set)
    for p in [p1, p2]:
        for i in range(len(p)):
            edges[p[i]].add(p[(i - 1) % len(p)])
            edges[p[i]].add(p[(i + 1) % len(p)])

    tour = []
    current = random.choice(p1)
    while len(tour) < len(p1):
        tour.append(current)
        for e in edges.values():
            e.discard(current)
        if edges[current]:
            current = min(edges[current], key=lambda x: len(edges[x]))
        else:
            unused = list(set(p1) - set(tour))
            current = random.choice(unused) if unused else None
    return tour