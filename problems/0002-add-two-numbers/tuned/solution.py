# @algo Digits as a string: Python adds the whole numbers as big integers in C
# @in l1 = "".join(map(str, lc.from_list($)))
# @in l2 = "".join(map(str, lc.from_list($)))
# @out = lc.to_list([int(c) for c in $])
class Solution:
    def addTwoNumbers(self, l1: str, l2: str) -> str:
        return str(int(l1[::-1]) + int(l2[::-1]))[::-1]
