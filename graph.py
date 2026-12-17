import osmnx as ox

def graph():
    # Gets the nodes that are 250m away form the point (we're only concerned about walking through campus)
    G = ox.graph_from_point((44.974830, -93.235353), dist=250, network_type = "walk") # returns a directed multigraph (networkx.MultiDiGraph)

    # List of node IDs
    nodes = list(G.nodes())

    # Dijkstra uses indices instead of node IDs,
    # so we need two dictionaries to convert between them
    id_to_idx = {}
    idx_to_id = {}
    for idx, id in enumerate(nodes):
        id_to_idx[id] = idx
        idx_to_id[idx] = id

    # Initialize an empty adjacency list for each node
    adj = []
    for i in range(len(nodes)):
        adj.append([])

    # u is the source node
    # v is the target node
    # data contains information about the edge between u and v, including its length in meters
    for u,v,data in G.edges(data=True):
        u_idx = id_to_idx[u]
        v_idx = id_to_idx[v]

        # Use the length of the edge as the weight
        weight = data.get("length")
        adj[u_idx].append([v_idx, weight])


    return G, adj, idx_to_id
