// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root int[][] = Lc.flat($)
// @out int[] = $
class Solution {
    private static final int[] DEPTH = new int[101], VIEW = new int[101]; // 0 = no node

    public int[] rightSideView(int[][] tree) {
        int[] val = tree[0], left = tree[1], right = tree[2], depth = DEPTH, view = VIEW;
        int levels = 0;
        depth[1] = 0;
        for (int i = 1; i < val.length; i++) {
            int d = depth[i];
            view[d] = val[i];
            levels = Math.max(levels, d + 1);
            depth[left[i]] = d + 1;
            depth[right[i]] = d + 1;
        }
        return Arrays.copyOf(view, levels);
    }
}
