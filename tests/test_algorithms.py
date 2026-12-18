import unittest
from algorithms import bfs, dfs


class PathfindingTests(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "A": ["B", "C"],
            "B": ["A", "D"],
            "C": ["A", "D", "E"],
            "D": ["B", "C", "F"],
            "E": ["C"],
            "F": ["D"],
            "ISOLATED": []
        }

    def test_bfs_finds_shortest_route_by_edges(self):
        route = bfs(self.graph, "A", "F")
        self.assertEqual(len(route) - 1, 3)
        self.assertEqual(route[0], "A")
        self.assertEqual(route[-1], "F")

    def test_dfs_finds_a_valid_route(self):
        route = dfs(self.graph, "A", "F")
        self.assertTrue(route)
        self.assertEqual(route[0], "A")
        self.assertEqual(route[-1], "F")
        for first, second in zip(route, route[1:]):
            self.assertIn(second, self.graph[first])

    def test_no_route_returns_empty_list(self):
        self.assertEqual(bfs(self.graph, "A", "ISOLATED"), [])
        self.assertEqual(dfs(self.graph, "A", "ISOLATED"), [])

    def test_unknown_location_returns_empty_list(self):
        self.assertEqual(bfs(self.graph, "A", "UNKNOWN"), [])
        self.assertEqual(dfs(self.graph, "UNKNOWN", "A"), [])

    def test_same_start_and_destination(self):
        self.assertEqual(bfs(self.graph, "A", "A"), ["A"])
        self.assertEqual(dfs(self.graph, "A", "A"), ["A"])


if __name__ == "__main__":
    unittest.main()
