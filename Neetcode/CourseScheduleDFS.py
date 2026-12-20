
from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        preMap = {i: [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        path = set()

        def dfs(crs):
            if crs in path:
                return False

            if preMap[crs] == []:
                return True

            path.add(crs)

            for pre in preMap[crs]:
                if not dfs(pre):
                    return False

            path.remove(crs)
            preMap[crs] = []

            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True


# Main program
numCourses = 2
prerequisites = [[1, 0], [0, 1]]

result = Solution().canFinish(numCourses, prerequisites)
print(result)
