// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
class Solution {
    private static final int BITS = 18, MUL1 = 0x9E3779B9, MUL2 = 0xC2B2AE3D;
    private static final int[] FILTER = new int[1 << (BITS - 5)], CAND = new int[10000]; // kept between calls

    public int[] twoSum(int[] nums, int target) {
        int[] filter = FILTER, cand = CAND;
        int m = 0, left = 0;
        Arrays.fill(filter, 0);
        for (int x : nums) {
            int h = x * MUL1 >>> (32 - BITS);
            filter[h >>> 5] |= 1 << h; // shifts use the low 5 bits only
        }
        for (int i = 0; i < nums.length; i++) { // branch-free: keep i if the filter may contain its complement
            int h = (target - nums[i]) * MUL1 >>> (32 - BITS);
            cand[m] = i;
            m += filter[h >>> 5] >>> h & 1;
        }

        Arrays.fill(filter, 0);
        for (int k = 0; k < m; k++) {
            int h = nums[cand[k]] * MUL2 >>> (32 - BITS);
            filter[h >>> 5] |= 1 << h;
        }
        for (int k = 0; k < m; k++) {
            int h = (target - nums[cand[k]]) * MUL2 >>> (32 - BITS);
            cand[left] = cand[k];
            left += filter[h >>> 5] >>> h & 1;
        }

        for (int b = 1; b < left; b++) {
            for (int a = 0; a < b; a++) {
                if (nums[cand[a]] + nums[cand[b]] == target) return new int[] {cand[a], cand[b]};
            }
        }
        return new int[0];
    }
}
