import math

class TSP:
    def __init__(self, filename):
        self.name = ""
        self.dimension = 0
        self.cities = []  # List of (x, y)
        self.distance = []  # 2D distance matrix

        self._read_tsp_file(filename)
        self._compute_distance_matrix()

    def _read_tsp_file(self, filename):
        with open(filename, 'r') as f:
            section = None
            for line in f:
                line = line.strip()
                if line.startswith("NAME"):
                    self.name = line.split(":")[1].strip()
                elif line.startswith("DIMENSION"):
                    self.dimension = int(line.split(":")[1].strip())
                elif line.startswith("NODE_COORD_SECTION"):
                    section = "NODE_COORD"
                elif line.startswith("EOF"):
                    break
                elif section == "NODE_COORD":
                    parts = line.split()
                    x, y = float(parts[1]), float(parts[2])
                    self.cities.append((x, y))

    def _compute_distance_matrix(self):
        n = self.dimension
        self.distance = [[0.0]*n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j:
                    self.distance[i][j] = self._euclidean(self.cities[i], self.cities[j])

    def _euclidean(self, a, b):
        return round(math.hypot(a[0] - b[0], a[1] - b[1]))

    def get_distance(self, i, j):
        return self.distance[i][j]