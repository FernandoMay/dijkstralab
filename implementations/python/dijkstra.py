#!/usr/bin/env python3
"""
Dijkstra's Shortest Path Algorithm Implementation
Computer Networks Lab - 10 Node Network Topology
"""

import heapq
import os
from typing import List, Tuple, Optional

NUM_NODES = 10
INF = float('inf')


class Graph:
    """Graph class implementing Dijkstra's algorithm using adjacency matrix"""
    
    def __init__(self):
        """Initialize graph with INF values and 0 on diagonal"""
        self.adj_matrix = [[INF if i != j else 0 for j in range(NUM_NODES)] 
                          for i in range(NUM_NODES)]
    
    def load_from_file(self, filename: str) -> None:
        """Load adjacency matrix from file"""
        try:
            with open(filename, 'r') as file:
                for i in range(NUM_NODES):
                    row = list(map(int, file.readline().strip().split()))
                    for j in range(NUM_NODES):
                        if row[j] == -1:
                            self.adj_matrix[i][j] = INF
                        else:
                            self.adj_matrix[i][j] = row[j]
            print(f"Successfully loaded network topology from {filename}")
        except FileNotFoundError:
            print(f"File {filename} not found. Using sample network topology.")
            self._load_sample_network()
        except Exception as e:
            print(f"Error loading file: {e}. Using sample network topology.")
            self._load_sample_network()
    
    def _load_sample_network(self) -> None:
        """Load a sample 10-node network topology"""
        sample_matrix = [
            [0, 4, 2, -1, -1, -1, -1, -1, -1, -1],
            [4, 0, 1, 3, -1, -1, -1, -1, -1, -1],
            [2, 1, 0, 8, 5, -1, -1, -1, -1, -1],
            [-1, 3, 8, 0, 2, 5, -1, -1, -1, -1],
            [-1, -1, 5, 2, 0, 1, 6, -1, -1, -1],
            [-1, -1, -1, 5, 1, 0, 3, 7, -1, -1],
            [-1, -1, -1, -1, 6, 3, 0, 2, 4, -1],
            [-1, -1, -1, -1, -1, 7, 2, 0, 1, 3],
            [-1, -1, -1, -1, -1, -1, 4, 1, 0, 5],
            [-1, -1, -1, -1, -1, -1, -1, 3, 5, 0]
        ]
        
        for i in range(NUM_NODES):
            for j in range(NUM_NODES):
                if sample_matrix[i][j] == -1:
                    self.adj_matrix[i][j] = INF
                else:
                    self.adj_matrix[i][j] = sample_matrix[i][j]
    
    def print_matrix(self) -> None:
        """Print the adjacency matrix in a formatted way"""
        print("\nAdjacency Matrix:")
        print("    ", end="")
        for j in range(NUM_NODES):
            print(f"{j:3}", end="")
        print()
        
        for i in range(NUM_NODES):
            print(f"{i:3} ", end="")
            for j in range(NUM_NODES):
                if self.adj_matrix[i][j] == INF:
                    print("  ∞", end="")
                else:
                    print(f"{self.adj_matrix[i][j]:3}", end="")
            print()
        print()
    
    def dijkstra(self, source: int) -> Tuple[List[int], List[int]]:
        """
        Implement Dijkstra's algorithm using priority queue
        Returns distances and parent arrays for path reconstruction
        """
        # Initialize distances and parent arrays
        distances = [INF] * NUM_NODES
        parent = [-1] * NUM_NODES
        visited = [False] * NUM_NODES
        
        # Distance to source is 0
        distances[source] = 0
        
        # Priority queue: (distance, node)
        priority_queue = [(0, source)]
        
        while priority_queue:
            current_dist, u = heapq.heappop(priority_queue)
            
            # Skip if we've already visited this node
            if visited[u]:
                continue
            
            visited[u] = True
            
            # Update distances to adjacent nodes
            for v in range(NUM_NODES):
                if (not visited[v] and 
                    self.adj_matrix[u][v] != INF and 
                    current_dist + self.adj_matrix[u][v] < distances[v]):
                    
                    distances[v] = current_dist + self.adj_matrix[u][v]
                    parent[v] = u
                    heapq.heappush(priority_queue, (distances[v], v))
        
        return distances, parent
    
    def reconstruct_path(self, parent: List[int], target: int) -> List[int]:
        """Reconstruct path from source to target using parent array"""
        path = []
        current = target
        
        while current != -1:
            path.append(current)
            current = parent[current]
        
        return path[::-1]  # Reverse to get path from source to target
    
    def print_results(self, source: int, distances: List[int], parent: List[int]) -> None:
        """Print formatted results with paths"""
        print(f"\nShortest paths from Node {source}:")
        print("-" * 60)
        print(f"{'Target':<8} {'Distance':<12} {'Path':<30}")
        print("-" * 60)
        
        for target in range(NUM_NODES):
            print(f"{target:<8}", end="")
            
            if distances[target] == INF:
                print(f"{'Unreachable':<12} {'No path':<30}")
            else:
                print(f"{distances[target]:<12}", end="")
                path = self.reconstruct_path(parent, target)
                path_str = " -> ".join(map(str, path))
                print(f"{path_str:<30}")
        
        print("-" * 60)
    
    def compute_all_paths(self) -> None:
        """Compute shortest paths from all source nodes"""
        for source in range(NUM_NODES):
            distances, parent = self.dijkstra(source)
            self.print_results(source, distances, parent)
            
            if source < NUM_NODES - 1:
                input("\nPress Enter to continue to next source node...")


def print_header():
    """Print program header"""
    print("=" * 50)
    print("    Dijkstra's Shortest Path Algorithm")
    print("=" * 50)
    print(f"Network Topology: {NUM_NODES} nodes")
    print("=" * 50)


def main():
    """Main function to run the Dijkstra algorithm implementation"""
    print_header()
    
    # Create graph instance
    graph = Graph()
    
    # Try to load from file, fallback to sample if not found
    data_file = "data/sample_network.txt"
    if os.path.exists(data_file):
        print(f"Loading network topology from {data_file}...")
        graph.load_from_file(data_file)
    else:
        print("Using sample network topology...")
        graph._load_sample_network()
    
    # Display the network topology
    graph.print_matrix()
    
    # Interactive menu
    while True:
        print("\nChoose option:")
        print("1. Compute shortest paths from a specific source")
        print("2. Compute shortest paths from all sources")
        print("3. Exit")
        print("Enter choice (1, 2, or 3): ", end="")
        
        try:
            choice = int(input())
            
            if choice == 1:
                print(f"Enter source node (0-{NUM_NODES-1}): ", end="")
                source = int(input())
                
                if 0 <= source < NUM_NODES:
                    distances, parent = graph.dijkstra(source)
                    graph.print_results(source, distances, parent)
                else:
                    print(f"Invalid source node! Please enter a value between 0 and {NUM_NODES-1}.")
            
            elif choice == 2:
                graph.compute_all_paths()
            
            elif choice == 3:
                print("Exiting program...")
                break
            
            else:
                print("Invalid choice! Please enter 1, 2, or 3.")
        
        except ValueError:
            print("Invalid input! Please enter a valid number.")


if __name__ == "__main__":
    main()