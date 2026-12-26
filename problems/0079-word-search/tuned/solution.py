# @algo Board as bit masks: neighbours, matching letters and unvisited cells with a few bit operations
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        cells = defaultdict(int)  # letter -> bit mask of its cells
        near = {}  # cell -> bit mask of its neighbours
        for r, row in enumerate(board):
            for c, letter in enumerate(row):
                cell = 1 << 8 * r + c + 8
                cells[letter] |= cell
                near[cell] = cell << 1 | cell >> 1 | cell << 8 | cell >> 8
        at = [cells[letter] for letter in word]
        last = len(word) - 1

        def walk(i, options, free):
            """options: cells where letter i can be"""
            if i == last:
                return True
            i += 1
            while options:
                cell = options & -options
                options ^= cell
                rest = free ^ cell
                following = near[cell] & at[i] & rest
                if following and walk(i, following, rest):
                    return True
            return False

        return at[0] > 0 and walk(0, at[0], -1)
