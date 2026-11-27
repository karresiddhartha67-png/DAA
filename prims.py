import heapq


def prim_mst(n, edges):
    """
    Prim's algorithm using a min-heap.

    n     : number of vertices (labelled 0 .. n-1)
    edges : list of (u, v, weight) for an undirected graph

    Returns (total_weight, mst_edges), where mst_edges is a list of (u, v, weight).
    If the graph is disconnected, this returns the MST of the component containing vertex 0.
    """
    # Build adjacency list
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))

    visited = [False] * n
    mst_edges = []
    total_weight = 0

    # Heap entries: (weight, vertex, parent)
    heap = [(0, 0, -1)]

    while heap:
        w, u, parent = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True

        if parent != -1:
            mst_edges.append((parent, u, w))
            total_weight += w

        for weight, v in graph[u]:
            if not visited[v]:
                heapq.heappush(heap, (weight, v, u))

    return total_weight, mst_edges


if __name__ == "__main__":
    n = 5
    edges = [
        (0, 1, 2),
        (0, 3, 6),
        (1, 2, 3),
        (1, 3, 8),
        (1, 4, 5),
        (2, 4, 7),
        (3, 4, 9),
    ]

    total, mst = prim_mst(n, edges)
    print("Edges in MST:")
    for u, v, w in mst:
        print(f"  {u} - {v}  (weight {w})")
    print("Total weight:", total)
