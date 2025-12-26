#ffrom collections import queue
import heapq

class Graph:
    def __init__(self, size):
        self.size = size
        self.adj_matrix = [[0] * size for _ in range(size)]
        self.vertex_data = [''] * size

    def add_edge(self, u, v):
        if 0 <= u < self.size and 0 <= u < self.size:
            self.adj_matrix[u][v] = 1
            self.adj_matrix[v][u] = 1 # undirected graph
    def add_edge_weight(self, u, v, weight):
        if 0 <= u < self.size and 0 <= u < self.size:
            self.adj_matrix[u][v] = weight
            self.adj_matrix[v][u] = weight  # undirected graph
    def add_vertex_data(self, vertix, data):
        if 0 <= vertex < self.size:
            self.vertex_data[vertes] = data
    def print_graph(self):
        print("Adjecency Matrix: ")
        for row in self.adj_matrix:
            print(' '.join(map(str, row)))
        print("\nVertex Data: ")
        for vertex, data in enumerate(self.vertex_data):
            print(f'Vertex {vertex} : {data}')
   
def bfs(G, root): # where G is graph and root is the source node
    visited = [False] * (len(G))
    queue = [] 
    
    visited.append(root) # marked root as visited
    queue.append(root) # Inserting root in queue until all its neighbour vertices are marked
    while queue:
        node = queue.pop(0)
        print(node, end=" ")
        for neigh in G[node]:
            if neigh not in visited:
                visited.append(neigh)
                queue.append(neigh)
                   
def dfs_rec(graph, node, visited = None):
    if visited is None:
        visited =set()
    visited.add(node)
    print(node, end=' ')
    for neigbhour in graph[node]:
        if neigbhour not in visited:
            dfs_recurcive(graph, neigbhour, visited)
    
def dfs_recurcive(graph, node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        for neigbhour in graph[node]:
            dfs_recurcive(graph, neigbhour, visited)

def Bellman_Ford(graph, start):
    # step 1. initialize distance with infinity except start 
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # step 2. Relax the edge
    for _ in range(len(graph) - 1):
        for node in graph:
            for neighbour, weight in graph[node].items():
                if distances[node] != float('inf') and distances[node] + weight < distances[neighbour]:
                    distances[node] = distances[node] + weight
    
    # step 3. check for negative weight cycles
    for node in graph:
        for neigbhour, weight in graph[node].items():
            if distances[node] != float('inf') and distances[node] + weight < distances[neigbhour]:
                print("Graph contains negative cycle")
    return distances

def dijkstra(graph, start): # A weighted graph G with non-negative edge weights, and a distinguished vertex start of graph
    
    #initalize distances with inifinity for all node except start
    distances = {node: float('inf') for node in graph} # initialize D[s] = and D[v] = infinity
    distances[start] = 0
    heapq.heappush(pq, (0, start))     #pq = [(0, start)] # Priority queue contain all the vertices of G using the D labels as keys
   
    while pq: # while priority queue is not empty
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue
        
        for neighbour, weight in graph[current_node]:
           
            #perform the relaxation procedure on edge
            distance = current_distance + weight
            if distance < distances[neighbour]:
                distances[neighbour] = distance
                heapq.heappush(pq, (weight, neighbour))

    return distances  

'''     Minimum Spanning Tree: 
        1. PrimJarnik algprithm: an undirected, weighted, connected graph G with n vertices and m edges 
        2. Kruskal Algorithm: a simple connected weighted graph G with n vertices and m edge   '''
def prim(graph, start):
    mst = []
    visited = set([start])
    pq = [(cost, start, V) for V, cost in graph[start].items()]
    heapq.heapify(pq)

    while pq:
        cost, U, V = heapq.heappop(pq)

        if V not in visited:
            visited.add(V)
            mst.append((U, V, cost))
            for neigbhour, weight in graph[V].items():
                if neigbhour not in visited:
                    heapq.heappush(pq, (weight, V, neigbhour))
    return mst
   
def primJarnik(G):
    N = len(G)
    u = float('inf')
    node = [0] * N
    edge = 0
    print('Edge : Weight \n')
    while edge < N - 1:
        min = u
        x, y = 0, 0
        for i in range(N):
            if node[i]:
                for j in range(N):
                    if ((not node[j]) and G[i][j]):
                        if min > G[i][j]:
                            min = G[i][j]
                            x, y = i, j
        print(str(x) + ' - ' + str(y) + ' : ' +  str(G[x][y]))
        node[y] = True
        edge += 1                

class DisjointSet:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, x, y):
        xroot = self.find(x)
        yroot = self.find(y)

        if self.rank[xroot] < self.rank[yroot]:
            self.parent[xroot] = yroot
        elif self.rank[xroot] > self.rank[yroot]:
            self.parent[yroot] = xroot
        else:
            self.parent[yroot] = xroot
            self.rank[xroot] += 1

def kruskal_mst(graph):
    edges = [(w, u, v) for u, edges in graph.items() for v, w in edges.items()]
    edges.sort()
    
    vertices = list(graph.keys())
    ds = DisjointSet(vertices)

    mst = []

    for w, u, v in edges:
        if ds.find(u) != ds.find(v):
            ds.union(u, v)
            mst.append((u,v,w))
    return mst

def max_flow(graph, source, sink):
    max_flow = 0
    while True:
        flow, path = find_path(graph, source, sink)
        if not flow:
            break
        max_flow += flow
        v = sink
        while v != source:
            u = path[v]
            graph[u][v] -= flow
            graph[v][u] += flow
            v = u
    return max_flow

def find_path(graph, source, sink, path=[]):
    if source == sink:
        return (min(path), path)
    for node, capacity in graph[source].items():
        if capacity and node not in path:
            result = find_path(graph, node, sink, path + [capacity, node])
            if result is not None:
                return result
    return None

def MST_test():
    G= [[0, 9, 75, 0, 0],
        [9, 0, 95, 19, 42],
        [75, 95, 0, 51, 66],
        [0, 19, 51, 0, 31],
        [0, 42, 66, 31, 0]]
    primJarnik(G)

    graph = {
        'A': {'B': 1, 'C': 4},
        'B': {'A': 1, 'C': 2, 'D': 5},
        'C': {'A': 4, 'B': 2, 'D': 1},
        'D': {'B': 5, 'C': 1}
        }
    grp = {
        'A': {'B': 4, 'C': 2},
        'B': {'A': 4, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
        'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
        'E': {'C': 10, 'D': 2, 'F': 3},
        'F': {'D': 6, 'E': 3}
    }
    print('********************************************************')
    print("Minimum Spanning Tree: ", prim(graph, 'A'))
    print("Prim's Minimum Spanning Tree: ", prim(grp, 'A'))

    print("Kruskal Minimum Spanning Tree:", kruskal_mst(grp))
    print('********************************************************')

def ShortPath():
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('A', 1), ('C', 2), ('D', 5)],
        'C': [('A', 4), ('B', 2), ('D', 1)],
        'D': [('B', 5), ('C', 1)]
    }
    G = {
        'A': {'B': 3, 'C': 3},
        'B': {'A': 3, 'D': 3.5, 'E': 2.8},
        'C': {'A': 3, 'E': 2.8, 'F': 3.5},
        'D': {'B': 3.5, 'E': 3.1, 'G': 10},
        'E': {'B': 2.8, 'C': 2.8, 'D': 3.1, 'G': 7},
        'F': {'G': 2.5, 'C': 3.5}, 
        'G': {'F': 2.5, 'E': 7, 'D': 10}
    }
    node = 'A'


    graphs = {
        'A': {'B': -1, 'C': 4},
        'B': {'C': 3, 'D': 2, 'E': 2},
        'C': {},
        'D': {'B': 1, 'C': 5},
        'E': {'D': -3}
    }
    source = 'A'
    short_path = dijkstra(graph, node)
    short_dist = Bellman_Ford(graphs, source)
    #short_path = dijkstra(G, 'A')
    print(f'shortest distance from - dijkstra algo {node}: {short_path}\n')
    print(f'\nshortest distance from - bellman-Ford algo {source}: {short_dist}\n')
    to_F = short_path["D"]
    print(f'The shortest distance from A to D is {to_F}')

class algorithmProblem:
    def __init__(self, data):
        self.data = data
    def minPathSum(self):
        # Get the rows and column length
        m, n = len(self.data), len(self.data[0])
        print(self.data)
        
        # Initialize the dp metrix with the same dimentions as metrix
        dp = [[0 for _ in range(n)] for _ in range(m)]
        # dp = [[0] * n for _ in range(m)]
        print(dp)
        # set the value of the top-left cee
        dp[0][0] = self.data[0][0]
        print(dp)
        #Fill the first coloums
        for i in range(1, m):
            dp[i][0] = dp[i-1][0] + self.data[i][0]
        print(dp)
        # Fill the first row
        for j in range(1, n):
            dp[0][j] = dp[0][j-1] + self.data[0][j]
        print(dp)

        # Fill the rest of the grid
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + self.data[i][j]
        print(dp)
        return dp[-1][-1] #[m-1][n-1]
        '''
        for i in range(1, m):
            self.data[i][0] += self.data[i - 1][0]
        for j in range(1, n):
            self.data[0][j] += self.data[0][j - 1]
        print(self.data)
        for i in range(1, m):
            for j in range(1, n):
                self.data[i][j] += min(self.data[i - 1][j], self.data[i][j - 1])
        print(self.data)
        return self.data[-1][-1]
        '''

def main_problem():
    data1 = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2 ,1]
    ]
    data = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    MPS = algorithmProblem(data1)
    print(f'minimum path sum is : {MPS.minPathSum()} ')

def main():
    graph1 = {
        'A': ['B'],
        'B': ['A', 'C', 'H'],
        'C': ['B', 'D'],
        'D': ['C', 'E', 'G'],
        'E': ['D', 'F'],
        'F': ['E'], 'G': ['D'],
        'H': ['B', 'I', 'J', 'M'],
        'I': ['H'],
        'J': ['H', 'K'],
        'K': ['J', 'L'],
        'L': ['K'],
        'M': ['H']
    }

    graph = {
        '5': ['3', '7'],
        '3': ['2', '4'],
        '7': ['8'],
        '2': [],
        '4': ['8'],
        '8': []
    }
    visited = set()
    visited1 = []
    dfs_recurcive(graph1, 'A', visited)
    print('\n------Test----------*************')
    dfs_rec(graph1, 'A')

    print('\n---------------BFS_________')
    bfs(graph1, 'A')
    print('\n---------------')
    
    ShortPath()
    MST_test()
   
if __name__ == '__main__':
    main()
    main_problem()
   
