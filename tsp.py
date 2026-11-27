from itertools import permutations

INF = float("inf")


def tsp_held_karp(dist):
    """
    Exact TSP using Held-Karp dynamic programming (bitmask DP).
    Time: O(n^2 * 2^n), Space: O(n * 2^n). Practical up to ~20 cities.

    dist : n x n matrix of distances (dist[i][j] = cost from city i to j)
    Returns (min_cost, tour) where tour starts and ends at city 0.
    """
    n = len(dist)
    if n == 1:
        return 0, [0, 0]

    full = 1 << n
    # dp[mask][i] = min cost to start at 0, visit exactly the cities in mask, end at i
    dp = [[INF] * n for _ in range(full)]
    parent = [[-1] * n for _ in range(full)]
    dp[1][0] = 0

    for mask in range(full):
        if not (mask & 1):  # every valid subset must contain city 0
            continue
        for last in range(n):
            if not (mask & (1 << last)) or dp[mask][last] == INF:
                continue
            for nxt in range(n):
                if mask & (1 << nxt):
                    continue
                new_mask = mask | (1 << nxt)
                cost = dp[mask][last] + dist[last][nxt]
                if cost < dp[new_mask][nxt]:
                    dp[new_mask][nxt] = cost
                    parent[new_mask][nxt] = last

    # Close the tour by returning to city 0
    last_mask = full - 1
    best_cost, best_last = INF, -1
    for i in range(1, n):
        cost = dp[last_mask][i] + dist[i][0]
        if cost < best_cost:
            best_cost, best_last = cost, i

    # Rebuild the tour
    tour = [0]
    mask, cur = last_mask, best_last
    path = []
    while cur != -1:
        path.append(cur)
        prev = parent[mask][cur]
        mask ^= 1 << cur
        cur = prev
    tour += path[::-1][1:] if path and path[-1] == 0 else path[::-1]
    tour.append(0)
    return best_cost, tour


def tsp_brute_force(dist):
    """Exact TSP by trying every permutation. O(n!) - only for tiny inputs / checking."""
    n = len(dist)
    best_cost, best_tour = INF, None
    for perm in permutations(range(1, n)):
        tour = [0, *perm, 0]
        cost = sum(dist[tour[i]][tour[i + 1]] for i in range(n))
        if cost < best_cost:
            best_cost, best_tour = cost, tour
    return best_cost, best_tour


def tsp_nearest_neighbor(dist, start=0):
    """Fast heuristic (not guaranteed optimal): always go to the closest unvisited city."""
    n = len(dist)
    visited = [False] * n
    tour = [start]
    visited[start] = True
    cost = 0
    cur = start
    for _ in range(n - 1):
        nxt = min((j for j in range(n) if not visited[j]), key=lambda j: dist[cur][j])
        cost += dist[cur][nxt]
        visited[nxt] = True
        tour.append(nxt)
        cur = nxt
    cost += dist[cur][start]
    tour.append(start)
    return cost, tour


if __name__ == "__main__":
    cities = ["A", "B", "C", "D"]
    dist = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0],
    ]

    def show(title, result):
        cost, tour = result
        print(f"{title}: cost = {cost}, tour = {' -> '.join(cities[i] for i in tour)}")

    show("Held-Karp (exact)   ", tsp_held_karp(dist))
    show("Brute force (exact) ", tsp_brute_force(dist))
    show("Nearest neighbor    ", tsp_nearest_neighbor(dist))
