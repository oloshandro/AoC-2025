import math

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x != root_y:
            if self.size[root_x] < self.size[root_y]:
                root_x, root_y = root_y, root_x
            self.parent[root_y] = root_x
            self.size[root_x] += self.size[root_y]
            return True
        return False
    
    def get_circuit_size(self):
        sizes = []
        for i in range(len(self.parent)):
            if self.parent[i] == i:
                sizes.append(self.size[i])
        return sizes


def parse_input(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        points = []
        for line in lines:
            x, y, z = map(int, line.split(','))
            points.append((x, y, z))
    return points

def calculate_distance(p1, p2):
    # Straight-line distance (Euclidean distance) in 3D:
    # sqrt((x2-x1)^2 + (y2-y1)^2 + (z2-z1)^2)
    return math.sqrt(
        (p2[0] - p1[0])**2 + 
        (p2[1] - p1[1])**2 + 
        (p2[2] - p1[2])**2
    )

def build_edges(points):
    edges = []
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            dist = calculate_distance(points[i], points[j])
            edges.append((dist, i, j))
    return edges

# part 1
def run_kruskal(points, edges, limit=1000):
    dsu = DSU(len(points))
    
    edges.sort()  # Sort edges by distance
    for dist, u, v in edges[:limit]:
        dsu.union(u, v)
    return dsu  

def calculate_circuit_size(dsu):
    circuit_sizes = dsu.get_circuit_size()
    circuit_sizes.sort(reverse=True)
    
    while len(circuit_sizes) < 3:
        circuit_sizes.append(1)

    size1 = circuit_sizes[0]
    size2 = circuit_sizes[1]
    size3 = circuit_sizes[2]

    return size1 * size2 * size3

# part 2
def run_kruskal_full(points, edges):
    dsu = DSU(len(points))
    
    edges.sort()  # Sort edges by distance
    connections_made = 0
    last_connection_indices = None
    target_connections = len(points) - 1

    for dist, u, v in edges:
        if dsu.union(u, v):
            connections_made += 1
            last_connection_indices = (u, v)
            if connections_made == target_connections:
                break
    return dsu, last_connection_indices 

def calculate_final_product_x(points, last_connection_indices):
    i, j = last_connection_indices

    point_i = points[i] # (X_i, Y_i, Z_i)
    point_j = points[j] # (X_j, Y_j, Z_j)

    x_i = point_i[0]
    x_j = point_j[0]
    
    final_product = x_i * x_j

    return final_product



points = parse_input("AoC_2025/day_8/test_data.txt")
edges = build_edges(points)
dsu = run_kruskal(points, edges)
result = calculate_circuit_size(dsu)
print("Final Result:", result)

final_dsu, last_connection_indices = run_kruskal_full(points, edges)
final_circuits = final_dsu.get_circuit_size()
final_answer = calculate_final_product_x(points, last_connection_indices)
print("Product of X-coordinates of the last two connected boxes:", final_answer)