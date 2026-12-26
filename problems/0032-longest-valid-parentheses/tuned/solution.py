# @algo Same as the normal solution: the variant without branches was slower with the JIT
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        best = 0
        stack = [-1]  # indices of unmatched '(' on top of the last unmatched ')'
        for i, c in enumerate(s):
            if c == "(":
                stack.append(i)
                continue
            stack.pop()
            if not stack:
                stack.append(i)
            elif i - stack[-1] > best:
                best = i - stack[-1]
        return best
