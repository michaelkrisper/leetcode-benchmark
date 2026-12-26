# @algo Sorts short words, uses 26 times str.count (C code) as the key for long ones
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            # sorting is cheaper for short words, 26 fast counts for long ones
            key = "".join(sorted(s)) if len(s) < 30 else bytes(map(s.count, "abcdefghijklmnopqrstuvwxyz"))
            groups[key].append(s)
        return list(groups.values())
