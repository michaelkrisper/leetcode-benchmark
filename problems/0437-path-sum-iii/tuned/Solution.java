// @algo Tree as an array with indices instead of pointers (parents before children): the sums of the current path are next to each other in memory and are compared directly instead of being counted in a hash table
// @in root int[][] = Lc.flat($)
class Solution {
    private static final int[] DEPTH = new int[1001]; // 0 = no node
    private static final long[] SUMS = new long[1002]; // SUMS[d]: sum of the first d nodes on the path to the current one

    public int pathSum(int[][] tree, int targetSum) {
        int[] val = tree[0], left = tree[1], right = tree[2], depth = DEPTH;
        long[] sums = SUMS;
        int res = 0;
        depth[1] = 0;
        for (int i = 1; i < val.length; i++) {
            int d = depth[i];
            long sum = sums[d] + val[i], start = sum - targetSum;
            for (int k = 0; k <= d; k++) {
                if (sums[k] == start) res++;
            }
            sums[d + 1] = sum;
            depth[left[i]] = d + 1;
            depth[right[i]] = d + 1;
        }
        return res;
    }
}
