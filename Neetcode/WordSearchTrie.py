
from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.word_idx = -1


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        if not board or not board[0] or not words:
            return []

        root = TrieNode()

        # Build Trie
        for idx, word in enumerate(words):
            curr = root

            for ch in word:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()

                curr = curr.children[ch]

            curr.word_idx = idx

        rows, cols = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        result = []

        def dfs(r, c, node):

            ch = board[r][c]
            next_node = node.children.get(ch)

            if next_node is None:
                return

            # Word found
            if next_node.word_idx != -1:
                result.append(words[next_node.word_idx])
                next_node.word_idx = -1

            # Mark current cell visited
            board[r][c] = "#"

            # Explore four directions
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != "#"):

                    dfs(nr, nc, next_node)

            # Restore original character
            board[r][c] = ch

            # Remove unnecessary Trie branches
            if not next_node.children and next_node.word_idx == -1:
                del node.children[ch]

        # Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return result


# Main program
board = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]

words = ["oath", "pea", "eat", "rain"]

obj = Solution()
answer = obj.findWords(board, words)

print(answer)
