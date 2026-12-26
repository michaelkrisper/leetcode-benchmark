// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
class Solution {
    private static final int LIMIT = 10000, STEP = 512;

    public int[] topKFrequent(int[] nums, int k) {
        int[] freq = new int[2 * LIMIT + 1], classes = new int[100000 / STEP + 1], exact = new int[STEP];
        for (int x : nums) freq[x + LIMIT]++;
        // k-th largest frequency: first its class, then the exact value
        for (int x : freq) classes[x >>> 9]++;
        int c = classes.length - 1, f = STEP - 1, rest = k;
        while (classes[c] < rest) rest -= classes[c--];
        for (int x : freq) {
            int offset = x - c * STEP;
            if (offset >= 0 && offset < STEP) exact[offset]++;
        }
        while (exact[f] < rest) rest -= exact[f--];
        int least = c * STEP + f, n = 0;
        int[] res = new int[k];
        for (int v = 0; v < freq.length; v++) {
            if (freq[v] >= least) res[n++] = v - LIMIT;
        }
        return res;
    }
}
