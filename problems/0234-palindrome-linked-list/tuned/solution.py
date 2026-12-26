# @algo The list as a Python list: reversing and comparing run in C
# @in head = lc.from_list($)
class Solution:
    def isPalindrome(self, head: List[int]) -> bool:
        return head == head[::-1]
