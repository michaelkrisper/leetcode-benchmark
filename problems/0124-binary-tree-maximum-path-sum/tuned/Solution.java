// @algo Tree as an array with indices instead of pointers (parents before children): from back to front both children are already computed; no recursion
// @in root int[][] = Lc.flat($)
class Solution {
    private static final int[] GAIN = new int[30001]; // best path down from the node, at least 0; GAIN[0] = 0: no node

    public int maxPathSum(int[][] tree) {
        int[] val = tree[0], left = tree[1], right = tree[2], gain = GAIN;
        int best = Integer.MIN_VALUE;
        for (int i = val.length - 1; i > 0; i--) {
            int l = gain[left[i]], r = gain[right[i]];
            gain[i] = Math.max(0, val[i] + Math.max(l, r));
            best = Math.max(best, val[i] + l + r);
        }
        return best;
    }
}
