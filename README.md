# Intelligent Agent Simulation

A Python-based simulation of an intelligent agent navigating a grid environment using various search algorithms (BFS, DFS, Dijkstra, A*). This project demonstrates the core concepts of pathfinding and decision-making in Artificial Intelligence.

## Real-World Applications of this Technology

The algorithms implemented in this project are the foundation for many modern technologies:

### 1. Robotics and Autonomous Systems
*   **Warehouse Robots:** Optimizing paths to pick items in massive warehouses (e.g., Amazon Kiva robots) without collisions.
*   **Self-Driving Cars:** Planning trajectories, changing lanes, and navigating complex road networks.
*   **Vacuum Robots:** Mapping rooms and planning efficient cleaning routes.

### 2. Video Games (Game AI)
*   **NPC Navigation:** Non-Player Characters (NPCs) finding their way around obstacles in strategy games (RTS), MOBA, or RPGs using A*.
*   **Procedural Generation:** Using DFS/BFS to generate random mazes, dungeons, and terrain.

### 3. GPS and Navigation
*   **Route Planning:** Apps like Google Maps and Waze modeling road networks as graphs. They use advanced search algorithms (based on Dijkstra/A*) to find the fastest route, accounting for distance and traffic.

### 4. Logistics and Optimization
*   **Delivery Routing:** Planning the most efficient routes for delivery trucks (FedEx/UPS) to visit multiple stops.
*   **Network Routing:** Determining the optimal path for data packets to travel across the internet.

## Algorithms Implemented

*   **Breadth-First Search (BFS):** Explores all neighbors equally. Guarantees shortest path in unweighted grids.
*   **Depth-First Search (DFS):** Explores as deep as possible. Does not guarantee shortest path, but can be memory efficient.
*   **Dijkstra (Uniform Cost Search):** Prioritizes lower cost paths. Guarantees shortest path.
*   **A* (A-Star):** Uses a heuristic (Manhattan distance) to guide the search towards the goal. generally the fastest for pathfinding.

## How to Run

1.  **Install Prerequisites:**
    ```bash
    pip install pygame
    ```
2.  **Start the Simulation:**
    ```bash
    python main.py
    ```

## Controls

*   **Left Click:** Place Wall (Obstacle)
*   **Right Click:** Remove Wall
*   **Space:** Start Search
*   **C:** Clear All Walls
*   **Keys 1-4:** Select Algorithm
    *   `1`: BFS
    *   `2`: DFS
    *   `3`: A*
    *   `4`: Dijkstra
