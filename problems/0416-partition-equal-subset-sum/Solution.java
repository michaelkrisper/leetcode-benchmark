class Solution {
    public boolean canPartition(int[] nums) {
        int total = 0;
        for (int x : nums) total += x;
        if (total % 2 != 0) return false;
        int half = total / 2;
        var possible = new boolean[half + 1]; // sums of subsets of the numbers so far
        possible[0] = true;
        for (int x : nums) {
            for (int s = half; s >= x; s--) {
                if (possible[s - x]) possible[s] = true;
            }
        }
        return possible[half];
    }
}
