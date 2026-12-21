
from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # Build graph
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1

        # Add courses with zero prerequisites
        q = deque(
            i for i in range(numCourses)
            if indegree[i] == 0
        )

        order = []

        # BFS
        while q:
            curr = q.popleft()
            order.append(curr)

            for nxt in adj[curr]:
                indegree[nxt] -= 1

                if indegree[nxt] == 0:
                    q.append(nxt)

        # Check cycle
        if len(order) == numCourses:
            return order

        return []

# Main program
numCourses = 4
prerequisites = [
    [1, 0],
    [2, 0],
    [3, 1],
    [3, 2]
]

result = Solution().findOrder(numCourses, prerequisites)
print("Course Order:", result)