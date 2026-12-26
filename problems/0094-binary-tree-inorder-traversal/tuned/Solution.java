// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root int[][] = Lc.flat($)
// @out int[] = $
class Solution {
    private static final int[] SIZE = new int[128], START = new int[128];

    public int[] inorderTraversal(int[][] tree) {
        int[] val = tree[0], left = tree[1], right = tree[2];
        int[] size = SIZE, start = START; // nodes in the subtree, position of its first value; 0 = no node
        int[] res = new int[val.length - 1];
        size[0] = start[1] = 0;
        for (int i = val.length - 1; i > 0; i--) size[i & 127] = size[left[i] & 127] + size[right[i] & 127] + 1;
        for (int i = 1; i < val.length; i++) {
            int l = left[i] & 127, first = start[i & 127], at = first + size[l];
            res[at] = val[i];
            start[l] = first;
            start[right[i] & 127] = at + 1;
        }
        return res;
    }
}
