// @algo Guesses a random element and counts it without branches (SIMD by the JIT): two tries are enough on average
class Solution {
    private static int random = 1;

    public int majorityElement(int[] nums) {
        while (true) {
            random = random * 1664525 + 1013904223;
            int x = nums[(int) ((random & 0xFFFFFFFFL) * nums.length >>> 32)];
            if (others(nums, x) < nums.length - nums.length / 2) return x;
        }
    }

    private static int others(int[] nums, int x) {
        int n = 0;
        for (int i = 0; i < nums.length; i++) {
            int d = nums[i] ^ x;
            n += (d | -d) >>> 31; // 1 if different
        }
        return n;
    }
}
