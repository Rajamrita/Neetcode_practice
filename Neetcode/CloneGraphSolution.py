
from typing import Optional

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        clones = {}

        def dfs(curr: 'Node') -> 'Node':
            if curr in clones:
                return clones[curr]

            copy = Node(curr.val)
            clones[curr] = copy

            for nei in curr.neighbors:
                copy.neighbors.append(dfs(nei))

            return copy

        return dfs(node)

# Main program
node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)

# Create graph connections
node1.neighbors = [node2, node4]
node2.neighbors = [node1, node3]
node3.neighbors = [node2, node4]
node4.neighbors = [node1, node3]

obj = Solution()
cloned = obj.cloneGraph(node1)

# Print cloned graph
def printGraph(node):
    if not node:
        return

    visited = set()
    queue = [node]

    while queue:
        curr = queue.pop(0)

        if curr in visited:
            continue

        visited.add(curr)

        neighbors = [nei.val for nei in curr.neighbors]
        print(curr.val, "->", neighbors)

        for nei in curr.neighbors:
            if nei not in visited:
                queue.append(nei)

print("Cloned Graph:")
printGraph(cloned)

print("Original and clone are different objects:", node1 is not cloned)