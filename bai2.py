def has_cycle_undirected(graph):

    visited = set()

    def dfs(vertex, parent):

        visited.add(vertex)

        for neighbor in graph[vertex]:

            if neighbor not in visited:

                if dfs(neighbor, vertex):
                    return True

            elif neighbor != parent:
                return True

        return False

    for vertex in graph:

        if vertex not in visited:

            if dfs(vertex, None):
                return True

    return False


def has_cycle_directed(graph):

    WHITE = 0
    GRAY = 1
    BLACK = 2

    color = {vertex: WHITE for vertex in graph}

    def dfs(vertex):

        color[vertex] = GRAY

        for neighbor in graph[vertex]:

            if color[neighbor] == GRAY:
                return True

            if color[neighbor] == WHITE:

                if dfs(neighbor):
                    return True

        color[vertex] = BLACK

        return False

    for vertex in graph:

        if color[vertex] == WHITE:

            if dfs(vertex):
                return True

    return False


def compare_cycle_detection():

    print("\n=== SO SANH ===")
    print("Vo huong: dung parent")
    print("Co huong: dung WHITE/GRAY/BLACK")
    print("Do phuc tap: O(V + E)")


print("=== UNDIRECTED ===")

graph1 = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

print(has_cycle_undirected(graph1))

graph2 = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
}

print(has_cycle_undirected(graph2))

graph3 = {
    0: [1],
    1: [0],
    2: [3, 4],
    3: [2, 4],
    4: [2, 3]
}

print(has_cycle_undirected(graph3))

print("\n=== DIRECTED ===")

graph4 = {
    'A': ['B'],
    'B': ['C'],
    'C': ['A']
}

print(has_cycle_directed(graph4))

graph5 = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D'],
    'D': []
}

print(has_cycle_directed(graph5))

graph6 = {
    'A': ['B'],
    'B': ['C'],
    'C': [],
    'D': ['C']
}

print(has_cycle_directed(graph6))

compare_cycle_detection()