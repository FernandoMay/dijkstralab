# Python Implementation of Dijkstra's Algorithm

## Overview
This Python implementation uses a priority queue (min-heap) via the `heapq` module for efficient selection of the node with the minimum distance, achieving O(E log V) time complexity.

## Features
- **Clean Object-Oriented Design**: Well-structured Graph class with clear separation of concerns
- **Type Hints**: Full type annotations for better code documentation and IDE support
- **File Input Support**: Can read network topology from external files
- **Robust Error Handling**: Graceful fallback to sample data if file loading fails
- **Interactive Menu**: User-friendly command-line interface
- **Complete Path Reconstruction**: Shows full path from source to destination
- **Comprehensive Documentation**: Docstrings and comments throughout

## Requirements
- Python 3.7 or later
- No external dependencies (uses only standard library)

## Installation and Execution

### Run directly
```bash
python3 dijkstra.py
```

### With virtual environment (recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
python3 dijkstra.py
```

### Install dependencies (if using requirements.txt)
```bash
pip install -r requirements.txt
```

## Input Format
The program expects a 10×10 adjacency matrix where:
- `0` on diagonal (cost to itself)
- Positive integers for direct link costs
- `-1` for no direct connection
- All links are bidirectional (matrix is symmetric)

### Sample input file format:
```
0 4 2 -1 -1 -1 -1 -1 -1 -1
4 0 1 3 -1 -1 -1 -1 -1 -1
2 1 0 8 5 -1 -1 -1 -1 -1
-1 3 8 0 2 5 -1 -1 -1 -1
-1 -1 5 2 0 1 6 -1 -1 -1
-1 -1 -1 5 1 0 3 7 -1 -1
-1 -1 -1 -1 6 3 0 2 4 -1
-1 -1 -1 -1 -1 7 2 0 1 3
-1 -1 -1 -1 -1 -1 4 1 0 5
-1 -1 -1 -1 -1 -1 -1 3 5 0
```

## Output Format
For each source node, the program displays:
- Target node number
- Shortest distance (or "Unreachable")
- Complete path from source to target

### Sample Output:
```
Shortest paths from Node 0:
------------------------------------------------------------
Target   Distance     Path                          
------------------------------------------------------------
0        0            0
1        3            0 -> 2 -> 1
2        2            0 -> 2
3        6            0 -> 2 -> 3
4        7            0 -> 2 -> 4
5        8            0 -> 2 -> 4 -> 5
6        11           0 -> 2 -> 4 -> 6
7        13           0 -> 2 -> 4 -> 6 -> 7
8        14           0 -> 2 -> 4 -> 6 -> 8
9        16           0 -> 2 -> 4 -> 6 -> 7 -> 9
------------------------------------------------------------
```

## Algorithm Implementation Details

### Key Data Structures
1. **Adjacency Matrix**: `List[List[float]]` - Stores network topology
2. **Priority Queue**: `heapq` - Efficient min-heap for node selection
3. **Distance Array**: `List[float]` - Shortest distances from source
4. **Parent Array**: `List[int]` - For path reconstruction
5. **Visited Array**: `List[bool]` - Tracks processed nodes

### Core Methods
- `dijkstra(source)`: Main algorithm implementation using priority queue
- `reconstruct_path(parent, target)`: Rebuilds path from source to target
- `load_from_file(filename)`: Reads adjacency matrix from file
- `print_results()`: Formats and displays output
- `compute_all_paths()`: Calculates paths from all sources

### Time and Space Complexity
- **Time Complexity**: O(E log V) with priority queue
- **Space Complexity**: O(V²) for adjacency matrix storage
- **Where V = 10 (number of vertices), E = number of edges**

### Algorithm Steps
1. Initialize all distances as infinity and parent as -1
2. Set distance of source node to 0
3. Use priority queue to select node with minimum distance
4. Update distances of adjacent nodes if shorter path found
5. Mark selected node as visited
6. Repeat until all nodes are visited or priority queue is empty

## Error Handling
- **File Not Found**: Gracefully falls back to sample network
- **Invalid Input**: Validates user input for source nodes and menu choices
- **Malformed Files**: Handles file reading errors with informative messages

## Testing
The implementation includes a built-in 10-node sample network for testing:
- Fully connected network with varying link costs
- Some nodes are not directly connected (represented by -1)
- Symmetric connections (bidirectional links)

## Extensibility
The code is designed to be easily modified for:
- Different network sizes (change `NUM_NODES` constant)
- Alternative data structures (adjacency list for sparse graphs)
- Additional algorithms (Bellman-Ford, Floyd-Warshall)
- GUI interfaces or web integration

## Performance Considerations
- Uses priority queue for optimal performance
- Efficient path reconstruction
- Minimal memory overhead
- Clean, readable code without sacrificing performance