
from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        if not board or not board[0] or not word:
            return False

        rows, cols = len(board), len(board[0])
        visited = set()

        def dfs(r, c, i):

            # All characters matched
            if i == len(word):
                return True

            # Check boundaries and character
            if (
                r < 0 or c < 0
                or r >= rows or c >= cols
                or (r, c) in visited
                or board[r][c] != word[i]
            ):
                return False

            # Mark cell as visited
            visited.add((r, c))

            # Explore four directions
            found = (
                dfs(r + 1, c, i + 1)
                or dfs(r - 1, c, i + 1)
                or dfs(r, c + 1, i + 1)
                or dfs(r, c - 1, i + 1)
            )

            # Backtrack
            visited.remove((r, c))

            return found

        # Start from every cell
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True

        return False


# Main program
board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"]
]

word = "ABCCED"

obj = Solution()
print(obj.exist(board, word))
