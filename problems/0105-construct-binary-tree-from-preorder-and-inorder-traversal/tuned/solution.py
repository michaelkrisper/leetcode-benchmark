# @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
# @out = lc.tree($)
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Tuple[List[int], List[int], List[int]]:
        # The preorder walk goes down to the left until it reaches the next value of the inorder walk.
        n = len(preorder) + 1
        vals = [None] + preorder
        left, right = [0] * n, [0] * n
        stack = [0]  # nodes without a right child yet
        j = 0
        for i in range(1, n):
            parent = 0
            while vals[stack[-1]] == inorder[j]:
                parent = stack.pop()
                j += 1
            if parent:
                right[parent] = i
            else:
                left[stack[-1]] = i
            stack.append(i)
        return vals, left, right
