// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root int[][] = Lc.flat($)
// @out Solution.Levels = $.toLists()
class Solution {
    /** All levels one after the other and the end of each level. */
    record Levels(int[] vals, int[] ends) {
        int[][] toLists() {
            var out = new int[ends.length][];
            for (int i = 0, start = 0; i < ends.length; start = ends[i++]) out[i] = Arrays.copyOfRange(vals, start, ends[i]);
            return out;
        }
    }

    private static final int[] DEPTH = new int[2001], START = new int[2002]; // 0 = no node

    public Levels levelOrder(int[][] tree) {
        int[] val = tree[0], left = tree[1], right = tree[2], depth = DEPTH, start = START;
        int levels = 0;
        depth[1] = 0;
        for (int i = 1; i < val.length; i++) {
            int d = depth[i] + 1;
            start[d]++;
            levels = Math.max(levels, d);
            depth[left[i]] = d;
            depth[right[i]] = d;
        }
        for (int d = 0; d < levels; d++) start[d + 1] += start[d];
        var res = new Levels(new int[val.length - 1], Arrays.copyOfRange(start, 1, levels + 1));
        for (int i = 1; i < val.length; i++) res.vals[start[depth[i]]++] = val[i];
        Arrays.fill(start, 0, levels + 1, 0);
        return res;
    }
}
