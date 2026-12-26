class Solution {
    public List<List<Integer>> subsets(int[] nums) {
        var res = new ArrayList<List<Integer>>(1 << nums.length);
        extend(nums, 0, new ArrayList<>(), res);
        return res;
    }

    private static void extend(int[] nums, int start, List<Integer> path, List<List<Integer>> res) {
        res.add(new ArrayList<>(path));
        for (int i = start; i < nums.length; i++) {
            path.add(nums[i]);
            extend(nums, i + 1, path, res);
            path.removeLast();
        }
    }
}
