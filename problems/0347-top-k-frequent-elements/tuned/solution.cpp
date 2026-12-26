// @algo Counter table instead of a hash map; a second count of the frequencies in two stages finds the k-th largest, no sorting
class Solution {
    static constexpr int LIMIT = 10000, STEP = 512;

public:
    vector<int> topKFrequent(span<const int> nums, int k) {
        array<int, 2 * LIMIT + 1> freq{};
        array<int, 100000 / STEP + 1> classes{};
        array<int, STEP> exact{};
        for (int x : nums) ++freq[x + LIMIT];
        // k-th largest frequency: first its class, then the exact value
        for (unsigned f : freq) ++classes[f / STEP];
        int c = classes.size() - 1, f = STEP - 1, rest = k;
        while (classes[c] < rest) rest -= classes[c--];
        for (int x : freq) {
            unsigned offset = x - c * STEP;
            if (offset < STEP) ++exact[offset];
        }
        while (exact[f] < rest) rest -= exact[f--];
        int least = c * STEP + f, n = 0;
        vector<int> res(k + 1);
        for (int v = 0; v < (int)freq.size(); ++v) {
            res[n] = v - LIMIT;
            n += freq[v] >= least;
        }
        res.pop_back();
        return res;
    }
};
