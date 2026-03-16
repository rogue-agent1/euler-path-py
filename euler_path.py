"""Eulerian Path/Circuit — Hierholzer's algorithm."""
from collections import defaultdict

def find_euler_path(edges, directed=False):
    graph = defaultdict(list)
    degree = defaultdict(int)
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)
        if directed:
            degree[u] += 1
            degree[v] -= 1
    # Find start
    start = edges[0][0]
    if directed:
        for v in degree:
            if degree[v] == 1: start = v; break
    else:
        for v in graph:
            if len(graph[v]) % 2 == 1: start = v; break
    # Hierholzer
    stack = [start]
    path = []
    edge_count = defaultdict(lambda: defaultdict(int))
    for u, v in edges:
        edge_count[u][v] += 1
        if not directed:
            edge_count[v][u] += 1
    while stack:
        v = stack[-1]
        if graph[v]:
            u = graph[v].pop()
            if edge_count[v][u] > 0:
                edge_count[v][u] -= 1
                if not directed:
                    edge_count[u][v] -= 1
                    graph[u].remove(v)
                stack.append(u)
        else:
            path.append(stack.pop())
    return list(reversed(path))

if __name__ == "__main__":
    # Konigsberg-like (Eulerian circuit)
    edges = [(0,1),(1,2),(2,3),(3,0),(0,2),(2,1),(1,3),(3,2)]
    path = find_euler_path(edges, directed=True)
    print(f"Euler path: {path}")
    assert len(path) == len(edges) + 1
    print("All tests passed!")
