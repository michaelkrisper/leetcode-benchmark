# @algo Builds combinations in groups by their sum, without recursion; a bit mask of the reachable remaining sums avoids dead ends
# @out = [list(c) for c in $]
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[Tuple[int, ...]]:
        # reach: bit s = s is a sum of this and the following candidates
        reach = []
        sums = 1
        for c in reversed(candidates):
            step = c
            while step <= target:
                sums |= sums << step
                step *= 2
            reach.append(sums)
        combos = [[] for _ in range(target + 1)]  # combinations by sum
        combos[0].append(())
        for c in candidates:
            rest = reach.pop()
            for total in range(c, target + 1):
                shorter = combos[total - c]
                if shorter and rest >> (target - total) & 1:
                    last = (c,)
                    combos[total] += [combo + last for combo in shorter]
        return combos[target]
