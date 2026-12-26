// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @out byte[] = Solution.toLists($)
class Solution {
    /** 16 bytes per subset: size, then the values. */
    public byte[] subsets(int[] nums) {
        byte[] res = new byte[16 << nums.length];
        int size = 16;
        for (int num : nums) {
            System.arraycopy(res, 0, res, size, size);
            for (int i = size; i < 2 * size; i += 16) res[i + ++res[i]] = (byte) num;
            size *= 2;
        }
        return res;
    }

    static List<List<Integer>> toLists(byte[] subsets) {
        var out = new ArrayList<List<Integer>>();
        for (int i = 0; i < subsets.length; i += 16) {
            var list = new ArrayList<Integer>();
            for (int k = 1; k <= subsets[i]; k++) list.add((int) subsets[i + k]);
            out.add(list);
        }
        return out;
    }
}
