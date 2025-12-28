from algorithms import breadth_first_search, depth_first_search, dijkstra_search, a_star_search

class Agent:
    def __init__(self, grid):
        self.grid = grid
        self.algorithm = "BFS"
    
    def set_algorithm(self, algorithm_name):
        self.algorithm = algorithm_name
        
    def find_path(self, start, goal):
        if self.algorithm == "BFS":
            return breadth_first_search(self.grid, start, goal)
        elif self.algorithm == "DFS":
            return depth_first_search(self.grid, start, goal)
        elif self.algorithm == "Dijkstra":
            return dijkstra_search(self.grid, start, goal)
        elif self.algorithm == "A*":
            return a_star_search(self.grid, start, goal)
        else:
            return {}, []
