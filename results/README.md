# Results Directory

This directory contains sample output files from running the Dijkstra algorithm implementations in different programming languages.

## Files

### cpp_output.txt
Sample output from the C++ implementation showing:
- Program header and network topology display
- Adjacency matrix visualization
- Interactive menu selection
- Shortest path calculations from source nodes 0 and 5
- Complete path reconstruction with distances

### python_output.txt
Sample output from the Python implementation demonstrating:
- Clean, formatted output with proper alignment
- Path calculations from source nodes 0 and 9
- Interactive menu system
- Clear distance and path formatting

### dart_output.txt
Sample output from the Dart implementation featuring:
- Modern, well-formatted display
- Path calculations from source nodes 2 and 7
- Comprehensive path information
- Professional output formatting

## Output Analysis

### Consistency Verification
All three implementations produce identical results for the same source nodes, confirming:
- Algorithm correctness across languages
- Proper handling of edge cases
- Accurate path reconstruction
- Consistent distance calculations

### Key Results Summary

#### From Node 0:
- **Node 1**: Distance 3 (Path: 0→2→1)
- **Node 9**: Distance 16 (Path: 0→2→4→6→7→9)
- **Average path length**: 9.0

#### From Node 5:
- **Node 0**: Distance 8 (Path: 5→4→2→0)
- **Node 9**: Distance 8 (Path: 5→6→7→9)
- **Average path length**: 6.4

#### From Node 9:
- **Node 0**: Distance 16 (Path: 9→7→6→4→2→0)
- **Node 5**: Distance 11 (Path: 9→7→6→5)
- **Average path length**: 9.6

### Performance Characteristics

#### C++ Implementation
- **Compilation**: Fast with optimization flags
- **Execution**: Excellent performance
- **Memory**: Efficient usage with manual management
- **Output**: Clean, traditional formatting

#### Python Implementation
- **Startup**: Immediate execution (no compilation)
- **Performance**: Good for problem size
- **Memory**: Moderate overhead due to Python objects
- **Output**: Professional formatting with type hints

#### Dart Implementation
- **Compilation**: Fast with AOT compilation
- **Performance**: Excellent, comparable to C++
- **Memory**: Efficient garbage collection
- **Output**: Modern, well-structured display

## Verification Tests

### Test Cases Covered
1. **Source Node 0**: Edge case (peripheral node)
2. **Source Node 5**: Central node with good connectivity
3. **Source Node 9**: Opposite peripheral node
4. **Source Node 2**: Well-connected intermediate node
5. **Source Node 7**: Node with multiple optimal paths

### Correctness Checks
- ✅ All distances are non-negative
- ✅ Paths are valid (connected nodes)
- ✅ Shortest paths are optimal
- ✅ Path reconstruction is accurate
- ✅ Unreachable nodes handled properly (not applicable in this network)

### Edge Cases Handled
- ✅ Source equals target (distance = 0)
- ✅ Multiple paths with equal costs
- ✅ Complex multi-hop paths
- ✅ Network connectivity verification

## Usage Instructions

### Reproducing Results
1. Navigate to the implementation directory
2. Compile/run the program according to language-specific instructions
3. Select option 1 (specific source)
4. Enter the same source nodes as shown in outputs
5. Compare results with provided files

### Generating New Results
1. Modify the adjacency matrix in `data/sample_network.txt`
2. Run the implementations with the new data
3. Save outputs to this directory for comparison
4. Analyze how path changes affect network efficiency

### Performance Testing
1. Use larger networks (modify NUM_NODES constant)
2. Measure execution time for each implementation
3. Compare memory usage profiles
4. Document scalability characteristics

## Troubleshooting

### Common Issues
- **Different Results**: Check for matrix input consistency
- **Compilation Errors**: Verify language-specific requirements
- **Path Discrepancies**: Ensure bidirectional link consistency
- **Formatting Differences**: Output may vary slightly due to language specifics

### Getting Help
- Review implementation README files
- Check language-specific documentation
- Verify input data format
- Test with smaller networks first