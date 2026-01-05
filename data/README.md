# Network Topology Data

This directory contains sample network topology files for testing Dijkstra's algorithm implementations.

## File Format

The adjacency matrix files follow this format:
- 10×10 matrix representing network topology
- Space-separated integer values
- Each row on a separate line
- `0` on diagonal (cost to itself)
- Positive integers for direct link costs
- `-1` for no direct connection
- All links are bidirectional (matrix is symmetric)

## Sample Networks

### sample_network.txt
A 10-node network with the following characteristics:
- Fully connected core network (nodes 0-2)
- Extended connectivity to peripheral nodes
- Varying link costs to demonstrate path optimization
- Some nodes not directly connected (requiring multi-hop paths)

### Network Visualization
```
    1 --(3)-- 3 --(2)-- 4 --(6)-- 6 --(4)-- 8 --(5)-- 9
    |         |         |         |         |
   (4)       (5)       (1)       (2)       (1)
    |         |         |         |         |
    0 --(2)-- 2 --(8)-- 5 --(3)-- 7 --(3)-- 9
```

### Link Cost Analysis
- **Direct connections**: 18 bidirectional links
- **Highest cost**: 8 (between nodes 2 and 3)
- **Lowest cost**: 1 (multiple connections)
- **Average cost**: ~3.2 for existing connections

## Expected Results

When running Dijkstra's algorithm on this network:
- Node 0 to Node 9: Shortest path should be 0→2→4→5→6→7→9 (cost: 16)
- Node 1 to Node 8: Shortest path should be 1→2→4→6→8 (cost: 14)
- Node 3 to Node 9: Shortest path should be 3→4→5→6→7→9 (cost: 14)

## Creating Custom Networks

To create your own network topology:
1. Create a new text file in this directory
2. Follow the 10×10 matrix format
3. Use -1 for no direct connection
4. Ensure the matrix is symmetric (bidirectional links)
5. Update the diagonal to 0s

Example of a custom network entry:
```
0 5 -1 -1 -1 -1 -1 -1 -1 -1
5 0 3 -1 -1 -1 -1 -1 -1 -1
-1 3 0 2 -1 -1 -1 -1 -1 -1
... (continue for all 10 rows)
```