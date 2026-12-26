class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        n = len(candidates)
        res = []
        path = []

        def extend(start: int, left: int) -> None:
            if left == 0:
                res.append(path[:])
                return
            for i in range(start, n):
                c = candidates[i]
                if c > left:
                    break
                path.append(c)
                extend(i, left - c)
                path.pop()

        extend(0, target)
        return res
