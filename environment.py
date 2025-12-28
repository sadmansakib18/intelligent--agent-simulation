class Grid:
    def __init__(self, width, height, cell_size):
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.obstacles = set()
        self.start = None
        self.goal = None

    def in_bounds(self, id):
        (x, y) = id
        return 0 <= x < self.width and 0 <= y < self.height

    def passable(self, id):
        return id not in self.obstacles

    def neighbors(self, id):
        (x, y) = id
        results = [(x + 1, y), (x, y - 1), (x - 1, y), (x, y + 1)]
        if (x + y) % 2 == 0: results.reverse() # Aesthetics
        results = filter(self.in_bounds, results)
        results = filter(self.passable, results)
        return list(results)

    def cost(self, from_node, to_node):
        return 1
