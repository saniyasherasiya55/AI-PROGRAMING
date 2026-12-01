# Program 9: Travelling Salesman Problem (brute force)
from itertools import permutations

# Distance matrix (4 cities: A, B, C, D)
cities = ["A", "B", "C", "D"]
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0],
]

n = len(cities)
start = 0                      # start from city A
best_cost = float("inf")
best_path = None

# try every possible order of the remaining cities
for perm in permutations(range(1, n)):
    path = [start] + list(perm) + [start]
    cost = 0
    for i in range(n):
        cost += dist[path[i]][path[i + 1]]
    if cost < best_cost:
        best_cost = cost
        best_path = path

print("Shortest path:", " -> ".join(cities[i] for i in best_path))
print("Minimum cost :", best_cost)
