INF = float("inf")


def floyd_warshall(n, edges, directed=True):
    """
    Floyd-Warshall all-pairs shortest paths.

    n        : number of vertices (labelled 0 .. n-1)
    edges    : list of (u, v, weight)
    directed : set False to treat edges as undirected

    Returns (dist, nxt, has_negative_cycle)
      dist[i][j] : shortest distance from i to j (INF if unreachable)
      nxt[i][j]  : next vertex after i on a shortest path to j (for path rebuilding)
    """
    dist = [[INF] * n for _ in range(n)]
    nxt = [[None] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0
        nxt[i][i] = i

    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w
            nxt[u][v] = v
        if not directed and w < dist[v][u]:
            dist[v][u] = w
            nxt[v][u] = u

    for k in range(n):
        for i in range(n):
            if dist[i][k] == INF:
                continue
            for j in range(n):
                if dist[k][j] == INF:
                    continue
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    nxt[i][j] = nxt[i][k]

    has_negative_cycle = any(dist[i][i] < 0 for i in range(n))
    return dist, nxt, has_negative_cycle


def get_path(nxt, u, v):
    """Rebuild the shortest path from u to v as a list of vertices ([] if none)."""
    if nxt[u][v] is None:
        return []
    path = [u]
    while u != v:
        u = nxt[u][v]
        path.append(u)
    return path


def print_matrix(dist):
    n = len(dist)
    print("     " + "".join(f"{j:>6}" for j in range(n)))
    for i in range(n):
        row = "".join(f"{'INF' if d == INF else d:>6}" for d in dist[i])
        print(f"{i:>4} {row}")


if __name__ == "__main__":
    n = 4
    edges = [
        (0, 1, 5),
        (0, 3, 10),
        (1, 2, 3),
        (2, 3, 1),
    ]

    dist, nxt, neg = floyd_warshall(n, edges, directed=True)

    if neg:
        print("Graph contains a negative cycle!")
    else:
        print("Shortest distance matrix:")
        print_matrix(dist)

        print("\nExample paths:")
        for u, v in [(0, 3), (1, 3), (3, 0)]:
            path = get_path(nxt, u, v)
            if path:
                print(f"  {u} -> {v}: {' -> '.join(map(str, path))}  (cost {dist[u][v]})")
            else:
                print(f"  {u} -> {v}: no path")
