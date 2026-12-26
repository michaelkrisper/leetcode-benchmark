# @algo No tree: a set and a sorted list with bisect, searching and comparing run in C
class Trie:

    def __init__(self):
        self.words = set()
        self.ordered = []

    def insert(self, word: str) -> None:
        if word not in self.words:
            self.words.add(word)
            bisect.insort(self.ordered, word)

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        # the first word that is not smaller starts with the prefix, or none does
        ordered = self.ordered
        i = bisect.bisect_left(ordered, prefix)
        return i < len(ordered) and ordered[i].startswith(prefix)
