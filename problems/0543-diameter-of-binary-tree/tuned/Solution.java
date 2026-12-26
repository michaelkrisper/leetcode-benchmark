// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root int[][] = Lc.flat($)
class Solution {
    private static final int[] HEIGHT = new int[10001]; // HEIGHT[0] = 0: no node

    public int diameterOfBinaryTree(int[][] tree) {
        int[] left = tree[1], right = tree[2], height = HEIGHT;
        int best = 0;
        for (int i = left.length - 1; i > 0; i--) {
            int l = height[left[i]], r = height[right[i]];
            height[i] = Math.max(l, r) + 1;
            best = Math.max(best, l + r);
        }
        return best;
    }
}
