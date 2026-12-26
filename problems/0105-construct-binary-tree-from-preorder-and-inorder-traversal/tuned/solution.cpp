// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @out = lc::tree($)
class Solution {
public:
    vector<lc::FlatNode> buildTree(span<const int> preorder, span<const int> inorder) {
        // The preorder walk goes down to the left until it reaches the next value of the inorder walk.
        array<unsigned short, 3001> stack;  // nodes without a right child yet
        int top = 0, j = 0, n = preorder.size();
        vector<lc::FlatNode> tree(n + 1);
        tree[0].val = INT_MIN;
        stack[0] = 0;
        for (int i = 1; i <= n; ++i) {
            tree[i].val = preorder[i - 1];
            int parent = 0;
            while (tree[stack[top]].val == inorder[j]) {
                parent = stack[top--];
                ++j;
            }
            (parent ? tree[parent].right : tree[stack[top]].left) = i;
            stack[++top] = i;
        }
        tree[0].left = 0;
        return tree;
    }
};
