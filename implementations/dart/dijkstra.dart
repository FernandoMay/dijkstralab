import 'dart:io';
import 'package:collection/priority_queue.dart';

/// Dijkstra's Shortest Path Algorithm Implementation
/// Computer Networks Lab - 10 Node Network Topology
class Graph {
  static const int numNodes = 10;
  static const int inf = 2147483647; // Maximum int value for infinity
  
  late List<List<int>> adjMatrix;
  
  Graph() {
    _initializeGraph();
  }
  
  /// Initialize graph with infinity values and 0 on diagonal
  void _initializeGraph() {
    adjMatrix = List.generate(
      numNodes,
      (i) => List.generate(
        numNodes,
        (j) => (i == j) ? 0 : inf,
      ),
    );
  }
  
  /// Load adjacency matrix from file
  Future<void> loadFromFile(String filename) async {
    try {
      final file = File(filename);
      if (!await file.exists()) {
        print('File $filename not found. Using sample network topology.');
        _loadSampleNetwork();
        return;
      }
      
      final lines = await file.readAsLines();
      if (lines.length < numNodes) {
        print('Invalid file format. Using sample network topology.');
        _loadSampleNetwork();
        return;
      }
      
      for (int i = 0; i < numNodes; i++) {
        final values = lines[i].trim().split(RegExp(r'\s+'));
        for (int j = 0; j < numNodes; j++) {
          final value = int.tryParse(values[j]) ?? -1;
          adjMatrix[i][j] = (value == -1) ? inf : value;
        }
      }
      
      print('Successfully loaded network topology from $filename');
    } catch (e) {
      print('Error loading file: $e. Using sample network topology.');
      _loadSampleNetwork();
    }
  }
  
  /// Load a sample 10-node network topology
  void _loadSampleNetwork() {
    final sampleMatrix = [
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
    ];
    
    for (int i = 0; i < numNodes; i++) {
      for (int j = 0; j < numNodes; j++) {
        adjMatrix[i][j] = (sampleMatrix[i][j] == -1) ? inf : sampleMatrix[i][j];
      }
    }
  }
  
  /// Print the adjacency matrix in a formatted way
  void printMatrix() {
    print('\nAdjacency Matrix:');
    stdout.write('    ');
    for (int j = 0; j < numNodes; j++) {
      stdout.write('${j.toString().padLeft(3)}');
    }
    print('');
    
    for (int i = 0; i < numNodes; i++) {
      stdout.write('${i.toString().padLeft(3)} ');
      for (int j = 0; j < numNodes; j++) {
        if (adjMatrix[i][j] == inf) {
          stdout.write('  ∞');
        } else {
          stdout.write('${adjMatrix[i][j].toString().padLeft(3)}');
        }
      }
      print('');
    }
    print('');
  }
  
  /// Implement Dijkstra's algorithm using priority queue
  DijkstraResult dijkstra(int source) {
    // Initialize distances and parent arrays
    final distances = List.filled(numNodes, inf);
    final parent = List.filled(numNodes, -1);
    final visited = List.filled(numNodes, false);
    
    // Distance to source is 0
    distances[source] = 0;
    
    // Priority queue: MapEntry(distance, node)
    final priorityQueue = PriorityQueue<MapEntry<int, int>>(
      (a, b) => a.key.compareTo(b.key),
    );
    priorityQueue.add(MapEntry(0, source));
    
    while (priorityQueue.isNotEmpty) {
      final entry = priorityQueue.removeFirst();
      final currentDist = entry.key;
      final u = entry.value;
      
      // Skip if we've already visited this node
      if (visited[u]) continue;
      
      visited[u] = true;
      
      // Update distances to adjacent nodes
      for (int v = 0; v < numNodes; v++) {
        if (!visited[v] &&
            adjMatrix[u][v] != inf &&
            currentDist + adjMatrix[u][v] < distances[v]) {
          
          distances[v] = currentDist + adjMatrix[u][v];
          parent[v] = u;
          priorityQueue.add(MapEntry(distances[v], v));
        }
      }
    }
    
    return DijkstraResult(distances, parent);
  }
  
  /// Reconstruct path from source to target using parent array
  List<int> reconstructPath(List<int> parent, int target) {
    final path = <int>[];
    int current = target;
    
    while (current != -1) {
      path.add(current);
      current = parent[current];
    }
    
    return path.reversed.toList();
  }
  
  /// Print formatted results with paths
  void printResults(int source, DijkstraResult result) {
    print('\nShortest paths from Node $source:');
    print('-' * 70);
    print('${'Target'.padRight(8)} ${'Distance'.padRight(12)} ${'Path'.padRight(40)}');
    print('-' * 70);
    
    for (int target = 0; target < numNodes; target++) {
      stdout.write('${target.toString().padRight(8)}');
      
      if (result.distances[target] == inf) {
        print('${'Unreachable'.padRight(12)} ${'No path'.padRight(40)}');
      } else {
        stdout.write('${result.distances[target].toString().padRight(12)}');
        final path = reconstructPath(result.parent, target);
        final pathStr = path.join(' -> ');
        print(pathStr.padRight(40));
      }
    }
    print('-' * 70);
  }
  
  /// Compute shortest paths from all source nodes
  Future<void> computeAllPaths() async {
    for (int source = 0; source < numNodes; source++) {
      final result = dijkstra(source);
      printResults(source, result);
      
      if (source < numNodes - 1) {
        print('\nPress Enter to continue to next source node...');
        await stdin.first;
      }
    }
  }
}

/// Class to store Dijkstra algorithm results
class DijkstraResult {
  final List<int> distances;
  final List<int> parent;
  
  DijkstraResult(this.distances, this.parent);
}

/// Print program header
void printHeader() {
  print('=' * 50);
  print('    Dijkstra\'s Shortest Path Algorithm');
  print('=' * 50);
  print('Network Topology: ${Graph.numNodes} nodes');
  print('=' * 50);
}

/// Main function to run the Dijkstra algorithm implementation
Future<void> main() async {
  printHeader();
  
  // Create graph instance
  final graph = Graph();
  
  // Try to load from file, fallback to sample if not found
  final dataFile = 'data/sample_network.txt';
  final file = File(dataFile);
  if (await file.exists()) {
    print('Loading network topology from $dataFile...');
    await graph.loadFromFile(dataFile);
  } else {
    print('Using sample network topology...');
    graph._loadSampleNetwork();
  }
  
  // Display the network topology
  graph.printMatrix();
  
  // Interactive menu
  while (true) {
    print('\nChoose option:');
    print('1. Compute shortest paths from a specific source');
    print('2. Compute shortest paths from all sources');
    print('3. Exit');
    stdout.write('Enter choice (1, 2, or 3): ');
    
    try {
      final choice = int.tryParse(stdin.readLineSync() ?? '');
      
      switch (choice) {
        case 1:
          stdout.write('Enter source node (0-${Graph.numNodes - 1}): ');
          final source = int.tryParse(stdin.readLineSync() ?? '');
          
          if (source != null && source >= 0 && source < Graph.numNodes) {
            final result = graph.dijkstra(source);
            graph.printResults(source, result);
          } else {
            print('Invalid source node! Please enter a value between 0 and ${Graph.numNodes - 1}.');
          }
          break;
          
        case 2:
          await graph.computeAllPaths();
          break;
          
        case 3:
          print('Exiting program...');
          return;
          
        default:
          print('Invalid choice! Please enter 1, 2, or 3.');
      }
    } catch (e) {
      print('Invalid input! Please enter a valid number.');
    }
  }
}