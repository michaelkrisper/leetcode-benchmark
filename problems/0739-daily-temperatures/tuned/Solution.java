// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        int[] day = new int[72]; // next day with each temperature - 30; place 71: no warmer day
        long low = 0, high = 1L << 71 - 64; // temperatures that a day before could be waiting for
        int[] res = new int[temperatures.length];
        for (int i = temperatures.length - 1; i >= 0; i--) {
            int t = temperatures[i] - 30;
            day[71] = i;
            if (t < 64) {
                low &= ~1L << t;
                res[i] = day[low != 0 ? Long.numberOfTrailingZeros(low) : 64 + Long.numberOfTrailingZeros(high)] - i;
                low |= 1L << t;
            } else {
                low = 0;
                high &= ~1L << t;
                res[i] = day[64 + Long.numberOfTrailingZeros(high)] - i;
                high |= 1L << t;
            }
            day[t] = i;
        }
        return res;
    }
}
