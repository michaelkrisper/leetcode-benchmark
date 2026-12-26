// @algo Tree as an array with indices instead of pointers (parents before children): one pass through the left half, every node knows its mirror node and hands it on to the children
// @in root int[][] = Lc.flat($)
class Solution {
    private static final int[] MIRROR = new int[1001]; // opposite node; 0 = no node

    public boolean isSymmetric(int[][] tree) {
        int[] val = tree[0], left = tree[1], right = tree[2], mirror = MIRROR;
        int end = right[1] > 0 ? right[1] : val.length; // the left half are the nodes 2..end-1
        boolean ok = (left[1] == 0) == (right[1] == 0);
        mirror[left[1]] = right[1];
        for (int i = 2; i < end; i++) {
            int j = mirror[i], a = left[i], b = right[i], c = right[j], d = left[j];
            if (val[i] != val[j] || (a == 0) != (c == 0) || (b == 0) != (d == 0)) ok = false;
            mirror[a] = c;
            mirror[b] = d;
        }
        return ok;
    }
}
