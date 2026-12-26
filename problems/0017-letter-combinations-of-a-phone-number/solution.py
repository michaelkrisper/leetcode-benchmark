KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        n = len(digits)
        res = []

        def extend(pos: int, prefix: str) -> None:
            if pos == n:
                res.append(prefix)
                return
            for c in KEYS[digits[pos]]:
                extend(pos + 1, prefix + c)

        extend(0, "")
        return res
