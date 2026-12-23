
from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        parent = list(range(n))
        rank = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        components = n

        for u, v in edges:
            ru, rv = find(u), find(v)

            if ru != rv:
                if rank[ru] < rank[rv]:
                    ru, rv = rv, ru

                parent[rv] = ru
                rank[ru] += rank[rv]

                components -= 1

        return components


# Main program
n = 5
edges = [[0, 1], [1, 2], [3, 4]]

result = Solution().countComponents(n, edges)
print("Connected Components:", result)
