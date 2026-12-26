# @algo Combines finished shorter words instead of searching bracket by bracket: only one string per result
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # the first pair encloses i pairs, the others follow
        words = [[""]]
        for k in range(n):
            words.append([f"({a}){b}" for i in range(k + 1) for a in words[i] for b in words[k - i]])
        return words[n]
