class Trie:

    def __init__(self):
        self.children = [None] * 26
        self.isWord = False

    def insert(self, word: str) -> None:
        node = self
        for c in word:
            i = ord(c) - 97
            child = node.children[i]
            if child is None:
                child = node.children[i] = Trie()
            node = child
        node.isWord = True

    def search(self, word: str) -> bool:
        node = self.find(word)
        return node is not None and node.isWord

    def startsWith(self, prefix: str) -> bool:
        return self.find(prefix) is not None

    def find(self, prefix: str) -> 'Optional[Trie]':
        node = self
        for c in prefix:
            node = node.children[ord(c) - 97]
            if node is None:
                return None
        return node
