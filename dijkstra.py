import heapq

def dijkstra(adj, src, dest):
    V = len(adj)

    # Min-heap storing (distance, vertex)
    pq = []

    # Initialize distances to infinity
    dist = [float('inf')] * V

    # Keep track of the previous node
    prev = [-1] * V

    # Distance from source to itself is 0
    dist[src] = 0
    heapq.heappush(pq, (0, src))

    while pq:

        d, u = heapq.heappop(pq)

        # Stop when we hit the destination
        if u == dest:
            break

        # Skip outdated entries
        if d > dist[u]:
            continue
        
        # Traverse adjacent vertices
        for v,weight in adj[u]:

            # Update distance if a shorter path is found
            if dist[v] > d + weight:
                dist[v] = d + weight
                prev[v] = u 
                heapq.heappush(pq, (dist[v], v))

    if dist[dest] == float("inf"):
        print("no path found")
        return None
    
    # Reconstruct the shortest path
    path = []

    current = dest
    while current != -1:
        path.append(current)
        current = prev[current]

    # Reverse the path to get source to destination order
    path.reverse()
    return path