class Solution {
    public List<List<Integer>> permute(int[] nums) {
        var res = new ArrayList<List<Integer>>();
        place(0, nums, res);
        return res;
    }

    private static void place(int pos, int[] nums, List<List<Integer>> res) {
        if (pos == nums.length) {
            var perm = new ArrayList<Integer>(nums.length);
            for (int x : nums) perm.add(x);
            res.add(perm);
            return;
        }
        for (int i = pos; i < nums.length; i++) {
            swap(nums, pos, i);
            place(pos + 1, nums, res);
            swap(nums, pos, i);
        }
    }

    private static void swap(int[] nums, int i, int j) {
        int x = nums[i];
        nums[i] = nums[j];
        nums[j] = x;
    }
}
