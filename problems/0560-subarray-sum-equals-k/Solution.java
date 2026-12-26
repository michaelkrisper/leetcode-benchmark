class Solution {
    public int subarraySum(int[] nums, int k) {
        var counts = new HashMap<Integer, Integer>(); // how often each prefix sum occurred
        counts.put(0, 1);
        int total = 0, res = 0;
        for (int x : nums) {
            total += x;
            res += counts.getOrDefault(total - k, 0);
            counts.merge(total, 1, Integer::sum);
        }
        return res;
    }
}
