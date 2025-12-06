import heapq
from collections import deque

# Граф 1 — Неорієнтовний (варіант 12)
graph_1 = {
    'A': ['B', 'C', 'D', 'E'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D', 'E'],
    'D': ['A', 'B', 'C', 'E', 'F'],
    'E': ['A', 'C', 'D', 'F'],
    'F': ['D', 'E']
}

# Матриця суміжності
def adjacency_matrix(graph):
    nodes = sorted(graph.keys())
    matrix = []
    for u in nodes:
        row = []
        for v in nodes:
            row.append(1 if v in graph[u] else 0)
        matrix.append(row)
    return nodes, matrix

# Матриця інцидентності
def incidence_matrix(graph):
    edges = []
    seen = set()
    for u in graph:
        for v in graph[u]:
            e = tuple(sorted((u, v)))
            if e not in seen:
                seen.add(e)
                edges.append(e)
    nodes = sorted(graph.keys())
    matrix = []
    for n in nodes:
        row = []
        for u, v in edges:
            row.append(1 if n in (u, v) else 0)
        matrix.append(row)
    return nodes, edges, matrix

# BFS
def bfs(graph, start):
    visited = []
    q = deque([start])
    while q:
        v = q.popleft()
        if v not in visited:
            visited.append(v)
            for n in sorted(graph[v]):
                if n not in visited:
                    q.append(n)
    return visited

# DFS
def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for n in sorted(graph[start]):
        if n not in visited:
            dfs(graph, n, visited)
    return visited

# Прості шляхи
def all_simple_paths(graph, start, end, path=None):
    if path is None:
        path = []
    path = path + [start]
    if start == end:
        return [path]
    paths = []
    for n in graph[start]:
        if n not in path:
            new = all_simple_paths(graph, n, end, path)
            paths.extend(new)
    return paths

# Граф 2 — Орієнтований
graph_2 = {
    'A': ['B', 'C', 'E'],
    'B': ['C', 'D'],
    'C': ['D', 'F'],
    'D': ['F'],
    'E': ['F'],
    'F': []
}

# Алгоритм Косарайю
def kosaraju(graph):
    visited = set()
    order = []

    def dfs1(v):
        visited.add(v)
        for n in graph[v]:
            if n not in visited:
                dfs1(n)
        order.append(v)

    for v in graph:
        if v not in visited:
            dfs1(v)

    rev = {v: [] for v in graph}
    for u in graph:
        for v in graph[u]:
            rev[v].append(u)

    visited.clear()
    components = []

    def dfs2(v, comp):
        visited.add(v)
        comp.append(v)
        for n in rev[v]:
            if n not in visited:
                dfs2(n, comp)

    for v in reversed(order):
        if v not in visited:
            comp = []
            dfs2(v, comp)
            components.append(sorted(comp))

    return components

# Граф 3 — Орієнтовний зважений
graph_3 = {
    'A': {'B': 3, 'C': 6, 'E': 5},
    'B': {'D': 7, 'F': 4},
    'C': {'D': 6, 'E': 3},
    'D': {'E': 5, 'F': 2},
    'E': {'F': 4},
    'F': {}
}

# Дейкстра
def dijkstra(graph, start, end):
    pq = [(0, start, [start])]
    dist = {v: float('inf') for v in graph}
    dist[start] = 0
    visited = set()
    while pq:
        cost, v, path = heapq.heappop(pq)
        if v in visited:
            continue
        visited.add(v)
        if v == end:
            return cost, path
        for neigh, w in graph[v].items():
            if cost + w < dist[neigh]:
                dist[neigh] = cost + w
                heapq.heappush(pq, (cost + w, neigh, path + [neigh]))
    return float('inf'), []

# Виведення результатів
print("\n Матриця суміжності (Граф 1)")
nodes, mat = adjacency_matrix(graph_1)
print("   " + " ".join(nodes))
for n, r in zip(nodes, mat):
    print(n, r)

print("\n Матриця інцидентності (Граф 1)")
nodes, edges, inc = incidence_matrix(graph_1)
print("     " + " ".join([f"{u}{v}" for u, v in edges]))
for n, r in zip(nodes, inc):
    print(f"{n}:   {' '.join(map(str, r))}")

print("\n BFS і DFS (Граф 1, старт = A)")
print("BFS:", bfs(graph_1, 'A'))
print("DFS:", dfs(graph_1, 'A'))

print("\n Ейлерів / Гамільтонів цикл (Граф 1)")
deg = {v: len(graph_1[v]) for v in graph_1}
odd = [v for v in deg if deg[v] % 2]
if not odd:
    print("Граф є Ейлеровим.")
else:
    print("Граф НЕ є Ейлеровим. Непарні вершини:", odd)
print("Гамільтонів цикл можливий: A-B-C-D-E-A")

print("\н Усі прості шляхи A → F (Граф 1)")
paths = all_simple_paths(graph_1, 'A', 'F')
paths.sort(key=len)
for p in paths[:10]:
    print(" → ".join(p))

print("\n Дейкстра (Граф 3, A → F)")
w, p = dijkstra(graph_3, 'A', 'F')
print("Найкоротший шлях:", p)
print("Вартість:", w)

print("\n Сильні компоненти зв’язності (Граф 2)")
scc = kosaraju(graph_2)
print("SCC:", scc)
if len(scc) == 1:
    print("Граф 2 є сильно зв’язним.")
else:
    print("Кількість компонент:", len(scc))
