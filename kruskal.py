class DSU:
    """Disjoint Set Union (Union-Find) with path compression and union by rank."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal_mst(n, edges):
    """
    Kruskal's algorithm.

    n     : number of vertices (labelled 0 .. n-1)
    edges : list of (u, v, weight) for an undirected graph

    Returns (total_weight, mst_edges), where mst_edges is a list of (u, v, weight).
    If the graph is disconnected, this returns a minimum spanning forest.
    """
    dsu = DSU(n)
    mst_edges = []
    total_weight = 0

    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w
            if len(mst_edges) == n - 1:
                break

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

    total, mst = kruskal_mst(n, edges)
    print("Edges in MST:")
    for u, v, w in mst:
        print(f"  {u} - {v}  (weight {w})")
    print("Total weight:", total)
