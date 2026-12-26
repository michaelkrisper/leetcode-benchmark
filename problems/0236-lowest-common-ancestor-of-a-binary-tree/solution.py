class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # Depth-first with an explicit path. Once the first node is found, res is its deepest
        # ancestor that is still on the path; the second node must be below it.
        path = [root]
        steps = [0]  # children already visited
        res = None
        while path:
            node = path[-1]
            step = steps[-1]
            if step == 0 and (node is p or node is q):
                if res:
                    return res
                res = node
            if step == 2:
                path.pop()
                steps.pop()
                if node is res:
                    res = path[-1]
                continue
            steps[-1] = step + 1
            child = node.right if step else node.left
            if child:
                path.append(child)
                steps.append(0)
        return res
