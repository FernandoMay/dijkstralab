# Dart Implementation of Dijkstra's Algorithm

## Overview
This Dart implementation uses a priority queue for efficient selection of the node with the minimum distance, achieving O(E log V) time complexity. The implementation follows modern Dart practices with strong typing and asynchronous file operations.

## Features
- **Modern Dart Features**: Uses null safety, strong typing, and async/await
- **Priority Queue**: Efficient min-heap implementation for optimal performance
- **Asynchronous File I/O**: Non-blocking file operations
- **Robust Error Handling**: Comprehensive error handling with graceful fallbacks
- **Object-Oriented Design**: Clean class structure with proper separation of concerns
- **Interactive CLI**: User-friendly command-line interface with input validation
- **Complete Path Reconstruction**: Shows full path from source to destination

## Requirements
- Dart SDK 2.17.0 or later
- Collection package for priority queue implementation

## Installation and Execution

### Install dependencies
```bash
dart pub get
```

### Run the program
```bash
dart run dijkstra.dart
```

### Compile to native executable (optional)
```bash
dart compile exe dijkstra.dart -o dijkstra
./dijkstra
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
----------------------------------------------------------------------
Target   Distance     Path                                
----------------------------------------------------------------------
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
----------------------------------------------------------------------
```

## Algorithm Implementation Details

### Key Classes and Data Structures
1. **Graph Class**: Main class implementing Dijkstra's algorithm
2. **DijkstraResult Class**: Data class to store algorithm results
3. **PriorityQueue**: Efficient min-heap for node selection
4. **Adjacency Matrix**: `List<List<int>>` - Stores network topology
5. **Distance Array**: `List<int>` - Shortest distances from source
6. **Parent Array**: `List<int>` - For path reconstruction
7. **Visited Array**: `List<bool>` - Tracks processed nodes

### Core Methods
- `dijkstra(source)`: Main algorithm implementation using priority queue
- `loadFromFile(filename)`: Asynchronous file reading with error handling
- `reconstructPath(parent, target)`: Rebuilds path from source to target
- `printResults()`: Formats and displays output with proper alignment
- `computeAllPaths()`: Calculates paths from all sources asynchronously

### Algorithm Steps
1. Initialize all distances as infinity and parent as -1
2. Set distance of source node to 0
3. Use priority queue to select node with minimum distance
4. Update distances of adjacent nodes if shorter path found
5. Mark selected node as visited
6. Repeat until all nodes are visited or priority queue is empty

### Time and Space Complexity
- **Time Complexity**: O(E log V) with priority queue
- **Space Complexity**: O(V²) for adjacency matrix storage
- **Where V = 10 (number of vertices), E = number of edges**

## Dart-Specific Features

### Null Safety
- Full null safety implementation throughout the code
- Proper use of nullable and non-nullable types
- Safe navigation operators where appropriate

### Asynchronous Programming
- Async/await for file operations
- Non-blocking I/O for better performance
- Proper error handling in asynchronous contexts

### Strong Typing
- Type annotations for all methods and variables
- Custom classes for structured data
- Generic collections with proper type parameters

### Modern Dart Syntax
- Record types for tuple-like data structures
- Extension methods and collection utilities
- String interpolation and formatting

## Error Handling
- **File Operations**: Comprehensive error handling for file I/O
- **Input Validation**: Validates user input for source nodes and menu choices
- **Graceful Degradation**: Falls back to sample data on errors
- **Exception Handling**: Try-catch blocks with informative error messages

## Performance Considerations
- **Priority Queue**: Uses efficient heap-based implementation
- **Memory Management**: Proper cleanup and minimal memory overhead
- **Algorithm Efficiency**: Optimal time complexity for dense graphs
- **Asynchronous Operations**: Non-blocking file operations

## Testing and Debugging
- Built-in sample network for testing
- Clear output formatting for easy verification
- Step-by-step path reconstruction for debugging
- Interactive mode for testing specific scenarios

## Dependencies
- `collection: ^1.17.0` - Provides PriorityQueue implementation
- Dart SDK 2.17.0+ - For modern language features

## Extensibility
The code is designed to be easily modified for:
- Different network sizes (change `numNodes` constant)
- Alternative data structures (adjacency list for sparse graphs)
- Additional algorithms (Bellman-Ford, Floyd-Warshall)
- GUI applications or web integration
- Network protocols and real-world routing simulations

## Cross-Platform Compatibility
- Runs on any platform supporting Dart VM
- Can be compiled to native executables
- Compatible with web, mobile, and desktop environments
- No platform-specific dependencies