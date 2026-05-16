#BFS and DFS Search Algorithms. Finds path from start node to goal node in a graph
"""
NAME: Samwel Omoga Abwao
Reg.NO: CIT-227-012/2024
COURSE: Foundation of AI
"""

from collections import deque

class Graph:
    def __init__(self):
        # Graph representation: adjacency list
        self.graph = {
            'A': ['B', 'C'],
            'B': ['A', 'D', 'E'],
            'C': ['A', 'F'],
            'D': ['B'],
            'E': ['B', 'F'],
            'F': ['C', 'E', 'G'],
            'G': ['F']
        }
    
    def bfs(self, start, goal):
        """
        Breadth First Search
        Returns: path from start to goal as a list
        """
        visited = set()
        queue = deque([[start]])
        
        print(f"BFS: Searching from {start} to {goal}")
        
        while queue:
            path = queue.popleft()
            node = path[-1]
            
            if node not in visited:
                visited.add(node)
                
                # Goal check
                if node == goal:
                    print(f"BFS Goal found! Path: {' -> '.join(path)}")
                    return path
                
                # Explore neighbors
                for neighbor in self.graph.get(node, []):
                    if neighbor not in visited:
                        new_path = list(path)
                        new_path.append(neighbor)
                        queue.append(new_path)
                        print(f"BFS Exploring: {new_path}")
        
        print(f"No path found from {start} to {goal}")
        return None
    
    def dfs(self, start, goal, path=None, visited=None):
        """
        Depth First Search (recursive)
        Returns: path from start to goal as a list
        """
        if path is None:
            path = [start]
        if visited is None:
            visited = set()
        
        visited.add(start)
        
        print(f"DFS Visiting: {' -> '.join(path)}")
        
        if start == goal:
            print(f"DFS Goal found! Path: {' -> '.join(path)}")
            return path
        
        for neighbor in self.graph.get(start, []):
            if neighbor not in visited:
                new_path = self.dfs(neighbor, goal, path + [neighbor], visited)
                if new_path:
                    return new_path
        
        return None
    
    def dfs_iterative(self, start, goal):
        """
        Depth First Search (iterative version)
        Returns: path from start to goal as a list
        """
        stack = [[start]]
        visited = set()
        
        print(f"DFS Iterative: Searching from {start} to {goal}")
        
        while stack:
            path = stack.pop()
            node = path[-1]
            
            if node not in visited:
                visited.add(node)
                
                if node == goal:
                    print(f"DFS Goal found! Path: {' -> '.join(path)}")
                    return path
                
                for neighbor in self.graph.get(node, []):
                    if neighbor not in visited:
                        new_path = list(path)
                        new_path.append(neighbor)
                        stack.append(new_path)
                        print(f"DFS Exploring: {new_path}")
        
        print(f"No path found from {start} to {goal}")
        return None


# Main execution
if __name__ == "__main__":
    g = Graph()
    
    print("="*50)
    print("TASK FOUR: BFS and DFS Search Algorithms")
    print("="*50)
    print("\nGraph Structure:")
    for node, edges in g.graph.items():
        print(f"  {node} -> {edges}")
    
    start_node = 'A'
    goal_node = 'G'
    
    print(f"\n{'='*50}")
    print(f"Searching from '{start_node}' to '{goal_node}'")
    print(f"{'='*50}\n")
    
    # BFS
    print("--- Breadth First Search (BFS) ---")
    bfs_path = g.bfs(start_node, goal_node)
    
    print("\n--- Depth First Search (DFS) ---")
    dfs_path = g.dfs(start_node, goal_node)
    
    print("\n--- DFS Iterative (Alternative) ---")
    dfs_iter_path = g.dfs_iterative(start_node, goal_node)
    
    print(f"\n{'='*50}")
    print("Summary of Results:")
    print(f"  BFS Path: {bfs_path}")
    print(f"  DFS Path: {dfs_path}")
    print(f"  DFS Iterative Path: {dfs_iter_path}")
    print(f"{'='*50}")