// @algo Counter table addressed directly by the prefix sum instead of a hash map, as large as the range of the sums
class Solution {
    private static short[] table = {}; // kept between calls

    public int subarraySum(int[] nums, int k) {
        int lo = 0, hi = 0, sum = 0, res = 0;
        for (int x : nums) {
            sum += x;
            lo = Math.min(lo, sum);
            hi = Math.max(hi, sum);
        }
        if (Math.abs(k) > hi - lo) return 0;
        int size = hi - lo + Math.abs(k) + 1;
        if (size > table.length) table = new short[size];
        else Arrays.fill(table, 0, size, (short) 0);
        short[] starts = table; // at sum + k: earlier prefix sums equal to sum
        sum = -lo + Math.max(-k, 0);
        starts[sum + k] = 1;
        for (int x : nums) {
            sum += x;
            res += starts[sum]; // at most 20001
            starts[sum + k]++;
        }
        return res;
    }
}
