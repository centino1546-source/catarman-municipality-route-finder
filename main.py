"""
Catarman Municipality Route Finder
A beginner-friendly console application using BFS and DFS.
Run: python main.py
"""

from graph import load_graph, display_locations
from algorithms import bfs, dfs


def choose_location(prompt, graph):
    names = list(graph)
    while True:
        value = input(prompt).strip()

        # The user may enter the number shown beside a location.
        if value.isdigit():
            number = int(value)
            if 1 <= number <= len(names):
                return names[number - 1]
            print(f"Please enter a number from 1 to {len(names)}.")
            continue

        if value in graph:
            return value

        # Also accept a location name regardless of letter case.
        matches = [name for name in names if name.casefold() == value.casefold()]
        if matches:
            return matches[0]

        print("Location not found. Enter its list number or exact name.")


def main():
    graph, _ = load_graph("data/catarman_graph.json")

    print("=" * 58)
    print("       CATARMAN MUNICIPALITY ROUTE FINDER")
    print("=" * 58)
    print("This is a simplified educational graph model of Catarman.")
    print("It is NOT a live GPS or turn-by-turn navigation system.\n")

    display_locations(graph)

    start = choose_location("\nStarting location (Point A): ", graph)
    destination = choose_location("Destination (Point B): ", graph)

    print("\nChoose an algorithm:")
    print("1. Breadth-First Search (BFS) - fewest edges in this unweighted graph")
    print("2. Depth-First Search (DFS) - finds a valid route, not necessarily shortest")

    while True:
        choice = input("> ").strip()
        if choice in ("1", "2"):
            break
        print("Please enter 1 for BFS or 2 for DFS.")

    if choice == "1":
        route = bfs(graph, start, destination)
        algorithm_name = "Breadth-First Search (BFS)"
    else:
        route = dfs(graph, start, destination)
        algorithm_name = "Depth-First Search (DFS)"

    print("\n" + "-" * 58)
    print(f"Algorithm: {algorithm_name}")
    if route:
        print("Route found:")
        print(" -> ".join(route))
        print(f"Number of road connections (edges): {len(route) - 1}")
    else:
        print("No route exists between those locations in the current graph.")
    print("-" * 58)
    print("\nReminder: The included connections are a sample model.")
    print("Verify and update the roads/connections with your group before submission.")


if __name__ == "__main__":
    main()
