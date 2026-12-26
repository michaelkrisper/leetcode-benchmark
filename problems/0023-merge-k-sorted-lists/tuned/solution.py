# @algo Sorts all values at once: sorted() finds the sorted runs by itself and merges them in C; lists instead of nodes
# @in lists = [lc.from_list(l) for l in $]
# @out = lc.to_list($)
class Solution:
    def mergeKLists(self, lists: List[List[int]]) -> List[int]:
        return sorted(itertools.chain.from_iterable(lists))
