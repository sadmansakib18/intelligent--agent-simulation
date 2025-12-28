import pygame
import sys

# Define Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
DARK_GRAY = (50, 50, 50)

class PygameVisualizer:
    def __init__(self, agent, width=800, height=800):
        pygame.init()
        self.agent = agent
        self.width = width
        self.height = height
        self.grid = agent.grid
        self.cell_size = self.grid.cell_size
        self.cols = self.grid.width
        self.rows = self.grid.height
        
        # Adjust window size to fit grid exactly + control panel space if needed
        self.window_width = self.cols * self.cell_size
        self.window_height = self.rows * self.cell_size 
        
        self.screen = pygame.display.set_mode((self.window_width, self.window_height))
        pygame.display.set_caption("Intelligent Agent Simulation")
        
        self.font = pygame.font.SysFont('Arial', 16)
        
        # User Interaction State
        self.placing_obstacles = True # Left click draws walls
        self.placing_start = False    # Logic handled in event loop
        self.placing_goal = False     # Logic handled in event loop
        
        self.path = []
        self.visited = {}

    def draw_grid(self):
        self.screen.fill(WHITE)
        
        for x in range(self.cols):
            for y in range(self.rows):
                rect = pygame.Rect(x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)
                
                # Default cell color
                color = WHITE
                
                # Obstacle
                if (x, y) in self.grid.obstacles:
                    color = BLACK
                
                # Visited Nodes (during search)
                elif (x, y) in self.visited:
                    color = CYAN
                    
                # Path
                if (x, y) in self.path:
                    color = YELLOW
                
                # Start
                if (x, y) == self.grid.start:
                    color = GREEN
                
                # Goal
                if (x, y) == self.grid.goal:
                    color = RED
                
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, GRAY, rect, 1) # Border

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # Mouse Input for placing walls/start/goal
            if pygame.mouse.get_pressed()[0]: # Left Click
                pos = pygame.mouse.get_pos()
                x = pos[0] // self.cell_size
                y = pos[1] // self.cell_size
                
                node = (x, y)
                if self.grid.in_bounds(node):
                    # Simple state machine for placement could be added here
                    # For now, let's toggle obstacles unless it's start or goal
                    if node != self.grid.start and node != self.grid.goal:
                        self.grid.obstacles.add(node)
                        
            if pygame.mouse.get_pressed()[2]: # Right Click to remove
                pos = pygame.mouse.get_pos()
                x = pos[0] // self.cell_size
                y = pos[1] // self.cell_size
                node = (x, y)
                if node in self.grid.obstacles:
                    self.grid.obstacles.remove(node)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.run_search()
                
                if event.key == pygame.K_c: # Clear Walls
                    self.grid.obstacles.clear()
                    self.path = []
                    self.visited = {}
                
                if event.key == pygame.K_1:
                    self.agent.set_algorithm("BFS")
                    self.run_search()
                if event.key == pygame.K_2:
                    self.agent.set_algorithm("DFS")
                    self.run_search()
                if event.key == pygame.K_3:
                    self.agent.set_algorithm("A*")
                    self.run_search()
                if event.key == pygame.K_4:
                    self.agent.set_algorithm("Dijkstra")
                    self.run_search()

    def run_search(self):
        if self.grid.start and self.grid.goal:
            self.visited, self.path = self.agent.find_path(self.grid.start, self.grid.goal)

    def run(self):
        clock = pygame.time.Clock()
        while True:
            self.handle_input()
            self.draw_grid()
            pygame.display.flip()
            clock.tick(60)
