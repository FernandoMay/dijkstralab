#include <iostream>
#include <vector>
#include <queue>
#include <climits>
#include <fstream>
#include <iomanip>
#include <algorithm>

using namespace std;

const int NUM_NODES = 10;
const int INF = INT_MAX;

class Graph {
private:
    vector<vector<int>> adjMatrix;
    
public:
    Graph() {
        adjMatrix.resize(NUM_NODES, vector<int>(NUM_NODES, INF));
        for (int i = 0; i < NUM_NODES; i++) {
            adjMatrix[i][i] = 0;
        }
    }
    
    void loadFromFile(const string& filename) {
        ifstream file(filename);
        if (!file.is_open()) {
            cerr << "Error: Could not open file " << filename << endl;
            return;
        }
        
        for (int i = 0; i < NUM_NODES; i++) {
            for (int j = 0; j < NUM_NODES; j++) {
                file >> adjMatrix[i][j];
                if (adjMatrix[i][j] == -1) {
                    adjMatrix[i][j] = INF;
                }
            }
        }
        file.close();
    }
    
    void printMatrix() const {
        cout << "Adjacency Matrix:" << endl;
        cout << "    ";
        for (int j = 0; j < NUM_NODES; j++) {
            cout << setw(3) << j;
        }
        cout << endl;
        
        for (int i = 0; i < NUM_NODES; i++) {
            cout << setw(3) << i << " ";
            for (int j = 0; j < NUM_NODES; j++) {
                if (adjMatrix[i][j] == INF) {
                    cout << setw(3) << "∞";
                } else {
                    cout << setw(3) << adjMatrix[i][j];
                }
            }
            cout << endl;
        }
        cout << endl;
    }
    
    void dijkstra(int source) {
        vector<int> distance(NUM_NODES, INF);
        vector<int> parent(NUM_NODES, -1);
        vector<bool> visited(NUM_NODES, false);
        
        distance[source] = 0;
        
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
        pq.push({0, source});
        
        while (!pq.empty()) {
            int u = pq.top().second;
            pq.pop();
            
            if (visited[u]) continue;
            visited[u] = true;
            
            for (int v = 0; v < NUM_NODES; v++) {
                if (!visited[v] && adjMatrix[u][v] != INF && 
                    distance[u] != INF && distance[u] + adjMatrix[u][v] < distance[v]) {
                    distance[v] = distance[u] + adjMatrix[u][v];
                    parent[v] = u;
                    pq.push({distance[v], v});
                }
            }
        }
        
        printResults(source, distance, parent);
    }
    
    void printResults(int source, const vector<int>& distance, const vector<int>& parent) const {
        cout << "Shortest paths from Node " << source << ":" << endl;
        cout << "----------------------------------------" << endl;
        cout << setw(8) << "Target" << setw(12) << "Distance" << setw(20) << "Path" << endl;
        cout << "----------------------------------------" << endl;
        
        for (int target = 0; target < NUM_NODES; target++) {
            cout << setw(8) << target;
            
            if (distance[target] == INF) {
                cout << setw(12) << "Unreachable" << setw(20) << "No path" << endl;
            } else {
                cout << setw(12) << distance[target];
                
                // Reconstruct path
                vector<int> path;
                int current = target;
                while (current != -1) {
                    path.push_back(current);
                    current = parent[current];
                }
                reverse(path.begin(), path.end());
                
                // Print path
                cout << setw(20);
                for (size_t i = 0; i < path.size(); i++) {
                    if (i > 0) cout << " -> ";
                    cout << path[i];
                }
                cout << endl;
            }
        }
        cout << endl;
    }
    
    void computeAllPaths() {
        for (int source = 0; source < NUM_NODES; source++) {
            dijkstra(source);
            cout << "Press Enter to continue to next source node...";
            cin.ignore();
            cin.get();
        }
    }
};

int main() {
    cout << "========================================" << endl;
    cout << "    Dijkstra's Shortest Path Algorithm" << endl;
    cout << "========================================" << endl;
    cout << "Network Topology: " << NUM_NODES << " nodes" << endl;
    cout << "========================================" << endl << endl;
    
    Graph graph;
    
    // Try to load from file, if not found, use sample data
    ifstream file("data/sample_network.txt");
    if (file.good()) {
        cout << "Loading network topology from file..." << endl;
        graph.loadFromFile("data/sample_network.txt");
    } else {
        cout << "Using sample network topology..." << endl;
        // Create a sample 10-node network
        int sampleMatrix[NUM_NODES][NUM_NODES] = {
            {0, 4, 2, -1, -1, -1, -1, -1, -1, -1},
            {4, 0, 1, 3, -1, -1, -1, -1, -1, -1},
            {2, 1, 0, 8, 5, -1, -1, -1, -1, -1},
            {-1, 3, 8, 0, 2, 5, -1, -1, -1, -1},
            {-1, -1, 5, 2, 0, 1, 6, -1, -1, -1},
            {-1, -1, -1, 5, 1, 0, 3, 7, -1, -1},
            {-1, -1, -1, -1, 6, 3, 0, 2, 4, -1},
            {-1, -1, -1, -1, -1, 7, 2, 0, 1, 3},
            {-1, -1, -1, -1, -1, -1, 4, 1, 0, 5},
            {-1, -1, -1, -1, -1, -1, -1, 3, 5, 0}
        };
        
        for (int i = 0; i < NUM_NODES; i++) {
            for (int j = 0; j < NUM_NODES; j++) {
                if (sampleMatrix[i][j] == -1) {
                    cout << setw(3) << "∞";
                } else {
                    cout << setw(3) << sampleMatrix[i][j];
                }
            }
            cout << endl;
        }
    }
    
    cout << endl;
    graph.printMatrix();
    
    cout << "Choose option:" << endl;
    cout << "1. Compute shortest paths from a specific source" << endl;
    cout << "2. Compute shortest paths from all sources" << endl;
    cout << "Enter choice (1 or 2): ";
    
    int choice;
    cin >> choice;
    
    if (choice == 1) {
        int source;
        cout << "Enter source node (0-9): ";
        cin >> source;
        
        if (source >= 0 && source < NUM_NODES) {
            graph.dijkstra(source);
        } else {
            cout << "Invalid source node!" << endl;
        }
    } else if (choice == 2) {
        graph.computeAllPaths();
    } else {
        cout << "Invalid choice!" << endl;
    }
    
    return 0;
}