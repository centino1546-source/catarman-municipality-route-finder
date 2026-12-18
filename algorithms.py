"""BFS and DFS implementations written for this project."""


def bfs(graph, start, destination):
    """
    Breadth-First Search.
    In an unweighted graph, BFS returns a route with the fewest edges.
    Returns a list of location names, or [] if no route exists.
    """
    if start not in graph or destination not in graph:
        return []

    queue = [start]
    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.pop(0)

        if current == destination:
            return reconstruct_path(parent, destination)

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return []


def dfs(graph, start, destination):
    """
    Iterative Depth-First Search.
    DFS finds a valid route if one exists, but it does not guarantee
    the route with the fewest edges.
    """
    if start not in graph or destination not in graph:
        return []

    stack = [start]
    visited = {start}
    parent = {start: None}

    while stack:
        current = stack.pop()

        if current == destination:
            return reconstruct_path(parent, destination)

        # Reverse keeps the displayed exploration order consistent
        # with the order of neighbors in the graph data.
        for neighbor in reversed(graph[current]):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    return []


def reconstruct_path(parent, destination):
    """Follow parent links backward, then reverse to get start -> destination."""
    route = []
    current = destination

    while current is not None:
        route.append(current)
        current = parent[current]

    route.reverse()
    return route
