// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root int[][] = Lc.flat($)
class Solution {
    private static final int[] SIZE = new int[10001]; // nodes in the subtree; SIZE[0] = 0: no node

    public int kthSmallest(int[][] tree, int k) {
        int[] left = tree[1], right = tree[2], size = SIZE;
        for (int i = left.length - 1; i > 0; i--) size[i] = size[left[i]] + size[right[i]] + 1;
        for (int i = 1;;) {
            int smaller = size[left[i]];
            if (k == smaller + 1) return tree[0][i];
            if (k <= smaller) {
                i = left[i];
            } else {
                k -= smaller + 1;
                i = right[i];
            }
        }
    }
}
