
class Solution:
    def solve(self, board: list[list[str]]) -> None:

        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])

        def dfs(r, c):

            if (
                r < 0 or r >= rows
                or c < 0 or c >= cols
                or board[r][c] != "O"
            ):
                return

            # Temporarily mark safe O
            board[r][c] = "#"

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # Check left and right boundaries
        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)

        # Check top and bottom boundaries
        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)

        # Convert surrounded O to X
        # Restore safe cells from # to O
        for r in range(rows):
            for c in range(cols):

                if board[r][c] == "O":
                    board[r][c] = "X"

                elif board[r][c] == "#":
                    board[r][c] = "O"

# Main program
board = [
    ["X", "X", "X", "X"],
    ["X", "O", "O", "X"],
    ["X", "X", "O", "X"],
    ["X", "O", "X", "X"]
]

obj = Solution()
obj.solve(board)

for row in board:
    print(row)