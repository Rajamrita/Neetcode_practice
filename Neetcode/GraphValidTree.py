
from typing import List

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n - 1:
            return False

        adj = {i: [] for i in range(n)}

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visit = set()

        def dfs(node, parent):
            if node in visit:
                return False

            visit.add(node)

            for nei in adj[node]:
                if nei == parent:
                    continue

                if not dfs(nei, node):
                    return False

            return True

        return dfs(0, -1) and len(visit) == n


# Main program
n = 5
edges = [
    [0, 1],
    [0, 2],
    [0, 3],
    [1, 4]
]

result = Solution().validTree(n, edges)
print("Valid Tree:", result)
