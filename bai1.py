from collections import deque

def build_graph(edges, directed=False):
    graph = {}

    for u, v in edges:
        if u not in graph:
            graph[u] = []

        if v not in graph:
            graph[v] = []

        graph[u].append(v)

        if not directed:
            graph[v].append(u)

    return graph


def bfs(graph, start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


def dfs_recursive(graph, start, visited=None, result=None):
    if visited is None:
        visited = set()

    if result is None:
        result = []

    visited.add(start)
    result.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, result)

    return result


def count_connected_components(graph):
    visited = set()
    components = []

    def bfs_component(start):
        queue = deque([start])

        visited.add(start)

        component = []

        while queue:
            vertex = queue.popleft()
            component.append(vertex)

            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return component

    for vertex in graph:
        if vertex not in visited:
            components.append(bfs_component(vertex))

    return len(components), components


edges = [
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'D'),
    ('C', 'D'),
    ('D', 'E')
]

print(build_graph(edges))
print(build_graph(edges, True))

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

print(bfs(graph, 'A'))
print(dfs_recursive(graph, 'A'))

graph2 = {
    'A': ['B'],
    'B': ['A'],
    'C': ['D', 'E'],
    'D': ['C'],
    'E': ['C'],
    'F': []
}

print(count_connected_components(graph2))