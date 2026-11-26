
from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])

        left, right = 0, m * n - 1

        while left <= right:
            mid = left + (right - left) // 2

            val = matrix[mid // n][mid % n]

            if val == target:
                return True

            elif val < target:
                left = mid + 1

            else:
                right = mid - 1

        return False


# Main program
matrix = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]

target = 3

obj = Solution()
print("Target found:", obj.searchMatrix(matrix, target))
