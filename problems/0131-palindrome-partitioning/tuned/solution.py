# @algo Builds the partitions of all suffixes from the back instead of using recursion; tuples instead of lists
# @out = [list(p) for p in $]
class Solution:
    def partition(self, s: str) -> List[Tuple[str, ...]]:
        n = len(s)
        parts = [[]] * n + [[()]]  # partitions of every suffix
        for i in range(n - 1, -1, -1):
            found = []
            for end in range(i + 1, n + 1):
                piece = s[i:end]
                if piece == piece[::-1]:
                    first = (piece,)
                    found += [first + rest for rest in parts[end]]
            parts[i] = found
        return parts[0]
