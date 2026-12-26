# @algo Looks back from the end and jumps along the results that are already known: no stack needed
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        for i in range(n - 2, -1, -1):
            t = temperatures[i]
            j = i + 1
            while temperatures[j] <= t:  # jump from there to its next warmer day
                step = res[j]
                if not step:
                    break
                j += step
            else:
                res[i] = j - i
        return res
