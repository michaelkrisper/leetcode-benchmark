# @algo Same as the normal solution: the variant without branches was slower with the JIT
class Solution:
    def isValid(self, s: str) -> bool:
        closer = {"(": ")", "[": "]", "{": "}"}
        stack = []
        for c in s:
            if c in closer:
                stack.append(closer[c])
            elif not stack or stack.pop() != c:
                return False
        return not stack
