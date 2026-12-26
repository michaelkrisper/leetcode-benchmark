// @algo Same as the normal solution: the JIT compiler turns the loop into SIMD by itself
class Solution {
    public int singleNumber(int[] nums) {
        int res = 0;
        for (int x : nums) res ^= x;
        return res;
    }
}
