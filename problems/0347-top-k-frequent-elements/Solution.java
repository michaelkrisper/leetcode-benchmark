class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        var counts = new HashMap<Integer, Integer>();
        for (int x : nums) counts.merge(x, 1, Integer::sum);
        var buckets = new ArrayList<List<Integer>>(Collections.nCopies(nums.length + 1, null)); // values by frequency
        counts.forEach((x, count) -> {
            if (buckets.get(count) == null) buckets.set(count, new ArrayList<>());
            buckets.get(count).add(x);
        });
        var res = new int[k];
        int found = 0;
        for (int count = nums.length; found < k; count--) {
            if (buckets.get(count) == null) continue;
            for (int x : buckets.get(count)) res[found++] = x;
        }
        return res;
    }
}
