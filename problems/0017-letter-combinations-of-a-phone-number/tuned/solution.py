# @algo First the pairs of both halves, then each with each: fewer temporary strings, only list comprehensions
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # pairs of digits first: fewer strings than digit by digit
        words = []
        for i in range(0, len(digits), 2):
            ends = KEYS[digits[i]]
            if i + 1 < len(digits):
                second = KEYS[digits[i + 1]]
                ends = [a + b for a in ends for b in second]
            words = [w + e for w in words for e in ends] if i else list(ends)
        return words
