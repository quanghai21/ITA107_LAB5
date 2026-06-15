from collections import deque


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


def topological_sort_dfs(graph):

    if has_cycle_directed(graph):
        return None

    visited = set()

    stack = []

    def dfs(vertex):

        visited.add(vertex)

        for neighbor in graph[vertex]:

            if neighbor not in visited:
                dfs(neighbor)

        stack.append(vertex)

    for vertex in graph:

        if vertex not in visited:
            dfs(vertex)

    return stack[::-1]


def topological_sort_kahn(graph):

    in_degree = {}

    for vertex in graph:
        in_degree[vertex] = 0

    for vertex in graph:

        for neighbor in graph[vertex]:
            in_degree[neighbor] += 1

    queue = deque()

    for vertex in graph:

        if in_degree[vertex] == 0:
            queue.append(vertex)

    result = []

    while queue:

        vertex = queue.popleft()

        result.append(vertex)

        for neighbor in graph[vertex]:

            in_degree[neighbor] -= 1

            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != len(graph):
        return None

    return result


def can_finish(num_courses, prerequisites):

    graph = {i: [] for i in range(num_courses)}

    for course, prereq in prerequisites:
        graph[prereq].append(course)

    return not has_cycle_directed(graph)


def find_order(num_courses, prerequisites):

    graph = {i: [] for i in range(num_courses)}

    for course, prereq in prerequisites:
        graph[prereq].append(course)

    result = topological_sort_kahn(graph)

    if result is None:
        return []

    return result


graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['D'],
    'D': []
}

print("Topo DFS:")
print(topological_sort_dfs(graph))

print()

print("Topo Kahn:")
print(topological_sort_kahn(graph))

print("\n=== COURSE SCHEDULE ===")

n1 = 4

prereqs1 = [
    [1, 0],
    [2, 0],
    [3, 1],
    [3, 2]
]

print(can_finish(n1, prereqs1))
print(find_order(n1, prereqs1))

n2 = 2

prereqs2 = [
    [1, 0],
    [0, 1]
]

print(can_finish(n2, prereqs2))
print(find_order(n2, prereqs2))