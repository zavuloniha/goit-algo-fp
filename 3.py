import heapq
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()
# G.add_edge("A", "B", weight=4)
# G.add_edge("A", "C", weight=2)
# G.add_edge("B", "C", weight=1)
# G.add_edge("B", "D", weight=5)
# G.add_edge("C", "D", weight=8)
# G.add_edge("C", "E", weight=10)
# G.add_edge("D", "E", weight=2)
# G.add_edge("D", "Z", weight=6)
# G.add_edge("E", "Z", weight=3)
G.add_edge("A", "B", weight=1)
G.add_edge("B", "C", weight=2)
G.add_edge("C", "D", weight=3)

def dijkstra(graph, start):
    shortest_paths = {vertex: float('inf') for vertex in graph.nodes()}
    shortest_paths[start] = 0

    priority_queue = [(0, start)]
    
    while priority_queue:
        current_dist, current_vertex = heapq.heappop(priority_queue)

        if current_dist > shortest_paths[current_vertex]:
            continue

        for neighbor in graph.neighbors(current_vertex):
            weight = graph[current_vertex][neighbor]["weight"]
            distance = current_dist + weight

            if distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return shortest_paths

start_vertex = "A"
shortest_paths = dijkstra(G, start_vertex)

print(f"Найкоротші відстані від вершини {start_vertex}:")
for v, d in shortest_paths.items():
    print(f"{start_vertex} -> {v} = {d}")

pos = nx.spring_layout(G)  
nx.draw_networkx_nodes(G, pos, node_size=700)
nx.draw_networkx_edges(G, pos, width=2)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
nx.draw_networkx_labels(G, pos, font_size=20, font_family="sans-serif")

plt.axis("off")
plt.show()
