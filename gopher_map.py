from dijkstra import dijkstra
from graph import graph
from map_view import view_route

def gopher_map():
    
    buildings = [
    "Bruininks Hall",
    "Appleby Hall",
    "Fraser Hall",
    "Kolthoff Hall",
    "Smith Hall",
    "Walter Library",
    "Johnston Hall",
    "Northrop",
    "Morrill Hall",
    "Tate Hall",
    "Murphy Hall",
    "Vincent Hall",
    "Ford Hall",
    "Amundson Hall",
    "Lind Hall",
    "Keller Hall",
    "Mechanical Engineering"
    ]

    # Match each building number to its node index
    building_node_idx = {
    1: 93,
    2: 229,
    3: 350,
    4: 96,
    5: 51,
    6: 34,
    7: 132,
    8: 221,
    9: 172,
    10: 60,
    11: 182,
    12: 35,
    13: 269,
    14: 309,
    15: 179,
    16: 234,
    17: 300
    }

    print(f"choose a number from 1 to {len(buildings)} to start from and go to:")
    for i, building in enumerate(buildings):
        print(f"{i+1}. {building}")
    starting_spot = int(input("At which building do you want to start? "))
    ending_spot = int(input("Where would you like to go to? "))

    start_node = building_node_idx[starting_spot]
    end_node = building_node_idx[ending_spot]

    # Get the graph, adjacency list, and index_to_id dictionary 
    G, adj, idx_to_id = graph()

    # Find the shortest path between the two buildings
    path = dijkstra(adj, start_node, end_node)

    if path == None:
        return

    # Convert the path from node indices to coordinates
    path_coordinates = convert_path_to_coordinates(path, G,idx_to_id)

    view_route(path_coordinates)


def convert_path_to_coordinates(path, G, idx_to_id):
    path_coordinates = []
    for node in path:
        node_id = idx_to_id[node]
        x = G.nodes[node_id]["x"] #longitude
        y= G.nodes[node_id]["y"] #latitude

        # TkinterMapView takes latitude first, then longitude
        path_coordinates.append((y,x))
    return path_coordinates



gopher_map()

