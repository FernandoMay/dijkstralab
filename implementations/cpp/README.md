# C++ Implementation of Dijkstra's Algorithm

## Overview
This implementation uses a priority queue (min-heap) for efficient selection of the node with the minimum distance, achieving O(E log V) time complexity where V is the number of vertices and E is the number of edges.

## Features
- **Efficient Implementation**: Uses priority queue for optimal performance
- **File Input**: Can read network topology from file
- **Fallback Data**: Includes sample 10-node network if no file found
- **Complete Path Reconstruction**: Shows full path from source to destination
- **Interactive Menu**: Choose specific source or compute all paths
- **Clear Output**: Formatted display of distances and paths

## Compilation and Execution

### Compile
```bash
make
```

### Run
```bash
make run
# or
./dijkstra
```

### Clean
```bash
make clean
```

## Input Format
The program expects a 10×10 adjacency matrix where:
- `0` on diagonal (cost to itself)
- Positive integers for direct link costs
- `-1` for no direct connection
- All links are bidirectional (matrix is symmetric)

## Output Format
For each source node, the program displays:
- Target node
- Shortest distance (or "Unreachable")
- Complete path from source to target

## Algorithm Details

### Data Structures Used
1. **Adjacency Matrix**: `vector<vector<int>>` - Stores network topology
2. **Priority Queue**: Min-heap for selecting minimum distance node
3. **Distance Array**: `vector<int>` - Stores shortest distances from source
4. **Parent Array**: `vector<int>` - For path reconstruction
5. **Visited Array**: `vector<bool>` - Tracks processed nodes

### Key Functions
- `loadFromFile()`: Reads adjacency matrix from file
- `dijkstra()`: Core algorithm implementation
- `printResults()`: Displays formatted output with path reconstruction
- `printMatrix()`: Shows the network topology

### Time Complexity
- **Overall**: O(V²) for adjacency matrix implementation
- **With Priority Queue**: O(E log V) for sparse graphs
- **Space Complexity**: O(V²) for adjacency matrix storage

## Sample Output
```
Shortest paths from Node 0:
----------------------------------------
  Target    Distance                 Path
----------------------------------------
       0           0                   0
       1           3           0 -> 2 -> 1
       2           2                   0 -> 2
       3           6           0 -> 2 -> 3
       4           7           0 -> 2 -> 4
       5           8           0 -> 2 -> 4 -> 5
       6          11           0 -> 2 -> 4 -> 6
       7          13           0 -> 2 -> 4 -> 6 -> 7
       8          14           0 -> 2 -> 4 -> 6 -> 8
       9          16           0 -> 2 -> 4 -> 6 -> 7 -> 9
```

## Dependencies
- C++11 or later
- Standard library only (no external dependencies)

## Testing
The implementation includes a built-in 10-node sample network for testing purposes.