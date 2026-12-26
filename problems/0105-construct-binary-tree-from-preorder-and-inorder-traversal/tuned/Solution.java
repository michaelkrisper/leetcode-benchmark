// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @out int[][] = Lc.tree($)
class Solution {
    private static final int[] STACK = new int[3001];

    /** Returns val, left and right. The preorder walk goes down to the left until it reaches the next value of the inorder walk. */
    public int[][] buildTree(int[] preorder, int[] inorder) {
        int[] stack = STACK; // nodes without a right child yet
        int n = preorder.length, top = 0, j = 0;
        int[] vals = new int[n + 1], left = new int[n + 1], right = new int[n + 1];
        vals[0] = Integer.MIN_VALUE;
        for (int i = 1; i <= n; i++) {
            int parent = 0;
            while (vals[stack[top]] == inorder[j]) {
                parent = stack[top--];
                j++;
            }
            if (parent > 0) right[parent] = i;
            else left[stack[top]] = i;
            vals[i] = preorder[i - 1];
            stack[++top] = i;
        }
        return new int[][] {vals, left, right};
    }
}
