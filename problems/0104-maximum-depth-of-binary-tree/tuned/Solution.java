// @algo Tree as an array with indices instead of pointers (parents before children): one pass hands the depth to the children, without a stack or branches
// @in root int[][] = Lc.flat($)
class Solution {
    private static final short[] DEPTH = new short[10001];

    public int maxDepth(int[][] tree) {
        int[] left = tree[1], right = tree[2];
        short[] depth = DEPTH; // 0 = no node
        int best = 0;
        depth[1] = 1;
        for (int i = 1; i < left.length; i++) {
            int d = depth[i];
            best = Math.max(best, d);
            depth[left[i]] = (short) (d + 1);
            depth[right[i]] = (short) (d + 1);
        }
        return best;
    }
}
