from environment import Grid
from agent import Agent
from visualizer import PygameVisualizer

def main():
    # Configuration
    WIDTH = 25  # cells
    HEIGHT = 25 # cells
    CELL_SIZE = 25 # pixels
    
    # Initialize Core Components
    grid = Grid(WIDTH, HEIGHT, CELL_SIZE)
    agent = Agent(grid)
    
    # Set default positions
    grid.start = (2, 2)
    grid.goal = (22, 22)
    
    # Initialize Visualizer
    vi = PygameVisualizer(agent)
    
    print("Intelligent Agent Simulation Started")
    print("Controls:")
    print("  Left Click: Place Wall")
    print("  Right Click: Remove Wall")
    print("  1: BFS")
    print("  2: DFS")
    print("  3: A*")
    print("  4: Dijkstra")
    print("  SPACE: Run Search")
    print("  C: Clear Walls")
    
    vi.run()

if __name__ == "__main__":
    main()
