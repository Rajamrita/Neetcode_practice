
class TrieNode:
    def __init__(self):
        self.children: dict[str, "TrieNode"] = {}
        self.is_end: bool = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root

        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()

            curr = curr.children[ch]

        curr.is_end = True

    def _walk(self, text: str) -> TrieNode | None:
        curr = self.root

        for ch in text:
            if ch not in curr.children:
                return None

            curr = curr.children[ch]

        return curr

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

# Main program
trie = PrefixTree()

trie.insert("apple")

print("Search apple:", trie.search("apple"))
print("Search app:", trie.search("app"))
print("Starts with app:", trie.startsWith("app"))

trie.insert("app")

print("Search app after insertion:", trie.search("app"))