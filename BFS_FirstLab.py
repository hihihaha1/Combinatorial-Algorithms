from collections import deque


def BFS(start, visited_vertex, graph, component):
    queue = deque([start])
    visited_vertex[start] = True
    component.append(start)
    while queue:
        current_vertex = queue.popleft()
        for neighbor_vertex in graph[current_vertex]:
            if not visited_vertex[neighbor_vertex]:
                visited_vertex[neighbor_vertex] = True
                component.append(neighbor_vertex)
                queue.append(neighbor_vertex)

with open('in_FirstLab.txt', 'r') as f:
    count_vertex = int(f.readline().strip())
    graph = []
    for i in range(count_vertex + 1):
        graph.append([])

    for i in range(1, count_vertex + 1):
        line = list(map(int, f.readline().strip().split()))
        for vertex in line:
            if vertex == 0:
                break
            graph[i].append(vertex)

    visited_vertex = []
    for i in range(count_vertex + 1):
        visited_vertex.append(False)
components = []

for vertex in range(1, count_vertex + 1):
    if not visited_vertex[vertex]:
        component = []
        BFS(vertex, visited_vertex, graph, component)
        components.append(sorted(component))

with open('out_FirstLab.txt', 'w') as f:
    f.write(f"{len(components)}\n")
    for component in components:
        f.write(" ".join(map(str, component)) + "\n")