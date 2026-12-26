# @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        letters = dict.fromkeys(s, 0)
        any_ = star = 0
        bit = 1  # bit j: part j of the pattern (a letter with its star)
        for c in p:
            if c == "*":
                star |= bit >> 1
                continue
            if c == ".":
                any_ |= bit
            elif c in letters:
                letters[c] |= bit
            bit <<= 1
        # Starred parts can be skipped: adding star carries a set bit through all following starred parts.
        state = 1 | ((1 & star) + star ^ star)
        for c in s:
            hit = state & (letters[c] | any_)
            stay = hit & star
            state = stay | (hit ^ stay) << 1
            state |= (state & star) + star ^ star
        return state & bit != 0
