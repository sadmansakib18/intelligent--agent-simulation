import unittest
from environment import Grid
from algorithms import breadth_first_search, a_star_search

class TestAlgorithms(unittest.TestCase):
    def setUp(self):
        self.grid = Grid(10, 10, 1)
        self.start = (0, 0)
        self.goal = (5, 5)

    def test_bfs_path_exists(self):
        came_from, path = breadth_first_search(self.grid, self.start, self.goal)
        self.assertTrue(len(path) > 0)
        self.assertEqual(path[0], self.start)
        self.assertEqual(path[-1], self.goal)

    def test_astar_path_exists(self):
        came_from, path = a_star_search(self.grid, self.start, self.goal)
        self.assertTrue(len(path) > 0)
        self.assertEqual(path[0], self.start)
        self.assertEqual(path[-1], self.goal)

    def test_obstacle_avoidance(self):
        # Create a wall
        for y in range(10):
            self.grid.obstacles.add((2, y))
        
        # Remove one block to make a hole
        self.grid.obstacles.remove((2, 5))
        
        came_from, path = a_star_search(self.grid, self.start, (4, 5))
        self.assertTrue(len(path) > 0)
        # Path must go through (2, 5)
        self.assertIn((2, 5), path)

if __name__ == '__main__':
    unittest.main()
