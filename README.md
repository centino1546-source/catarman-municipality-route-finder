# Catarman Municipality Route Finder

## Project Description

Catarman Municipality Route Finder is a Python console application that represents selected locations in Catarman, Northern Samar as a graph. The user selects a starting location, a destination, and an algorithm. The program then displays a route if one is available.

The project uses two graph traversal algorithms: Breadth-First Search (BFS) and Depth-First Search (DFS).

## Requirements

- Python 3.8 or newer
- No additional Python packages are required

## How to Run

1. Open the project folder in a terminal or in Visual Studio Code.
2. Run the program:

   ```bash
   python main.py
   ```

   On Windows, `py main.py` can also be used.
3. Select a starting location and a destination from the displayed list.
4. Enter `1` to use BFS or `2` to use DFS.

## Graph Representation

The locations are represented as **nodes**, while the roads or connections between them are represented as **edges**. The graph is stored in `data/catarman_graph.json` using an adjacency-list format.

The graph is undirected, which means each connection can be traveled in either direction. It is also unweighted, so all connections are treated equally. The program does not calculate actual travel distance or travel time.

The graph contains 18 locations. The connections represent a simplified model of the Catarman town-centre area. Some connections are estimated from map positions and should be checked against the actual roads before the project is presented as a real-world route map.

## Algorithms

### Breadth-First Search (BFS)

BFS checks nearby locations first using a queue. In an unweighted graph, it finds a route with the fewest edges.

### Depth-First Search (DFS)

DFS follows one path as far as possible before returning to check another path. It uses a stack. It can find a valid route, but the route is not always the one with the fewest edges.

Both algorithms are implemented in `algorithms.py`.

## Testing

Run the tests with:

```bash
python -m unittest discover -s tests -v
```

The tests check route searching with BFS and DFS, unavailable routes, unknown locations, and cases where the starting point and destination are the same.

## Group Members and Responsibilities

See `CONTRIBUTIONS.md` for the group members and their assigned project tasks.

## References

The Catarman location names and street layout were checked using the references listed in `docs/SOURCES_AND_VERIFICATION.md`.
