class Solution {
    public int longestConsecutive(int[] nums) {
        Set<Integer> seen = HashSet.newHashSet(nums.length);
        for (int x : nums) seen.add(x);
        int best = 0;
        for (int x : seen) {
            if (seen.contains(x - 1)) continue; // not the start of a run
            int end = x + 1;
            while (seen.contains(end)) end++;
            best = Math.max(best, end - x);
        }
        return best;
    }
}
