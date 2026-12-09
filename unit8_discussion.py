"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Handle an empty graph or a starting node that does not exist.
    if not graph or start not in graph:
        return []

    # A queue is used because BFS processes nodes in first-in,
    # first-out order, allowing it to visit one level at a time.
    queue = deque([start])

    # The visited set prevents the algorithm from visiting
    # the same node repeatedly or getting stuck in a cycle.
    visited = {start}

    # This list records the order in which nodes are visited.
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        # Add each unvisited neighbor to the queue so it can
        # be explored after the current node's neighbors.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # Unlike DFS, which explores one path as deeply as possible,
    # BFS explores nearby connections before moving to deeper levels.
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")

    # Each node represents a movie in a streaming platform.
    # Each edge connects movies with similar genres, actors,
    # or viewer interests.
    graph = {
        "Movie A": ["Movie B", "Movie C"],
        "Movie B": ["Movie A", "Movie D", "Movie E"],
        "Movie C": ["Movie A", "Movie F"],
        "Movie D": ["Movie B"],
        "Movie E": ["Movie B", "Movie F"],
        "Movie F": ["Movie C", "Movie E"]
    }

    # Display each movie and its connected movies.
    for movie, connections in graph.items():
        print(f"{movie}: {connections}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    start_node = "Movie A"
    print(f"Starting at {start_node}")
    print("Traversal order:", bfs(graph, start_node))

    # BFS visits the closest connected movies first before
    # exploring movies that are farther away.

    # Add a new movie and connect it to an existing movie.
    graph["Movie G"] = ["Movie D"]
    graph["Movie D"].append("Movie G")

    print("\nGraph after adding Movie G:")
    for movie, connections in graph.items():
        print(f"{movie}: {connections}")

    print("\nUpdated BFS traversal:")
    print(bfs(graph, start_node))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge case 1: Starting node does not exist.
    # BFS safely returns an empty list instead of causing an error.
    print("\nEdge Case 1: Missing starting node")
    print("Result:", bfs(graph, "Movie Z"))

    # Edge case 2: A graph with disconnected nodes.
    # BFS only visits nodes reachable from the starting node.
    disconnected_graph = {
        "Movie A": ["Movie B"],
        "Movie B": ["Movie A"],
        "Movie C": ["Movie D"],
        "Movie D": ["Movie C"]
    }

    print("\nEdge Case 2: Disconnected graph")
    print("Starting at Movie A")
    print("Result:", bfs(disconnected_graph, "Movie A"))
    print("Movies C and D are not visited because they are disconnected.")

    # Edge case 3: An empty graph.
    # BFS returns an empty list because there are no nodes to visit.
    print("\nEdge Case 3: Empty graph")
    print("Result:", bfs({}, "Movie A"))


if __name__ == "__main__":
    main()