// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
class MedianFinder {
    static constexpr int LIM = 100000, SIZE = 2 * LIM + 1;
    vector<uint16_t> count = vector<uint16_t>(SIZE);  // of each number + LIM
    vector<uint64_t> exists = vector<uint64_t>(SIZE / 64 + 1);
    int n = 0, low = 0, below = 0;  // low: lower median, below: how many numbers are smaller

    int next(int x) const {
        int w = ++x / 64;
        uint64_t bits = exists[w] >> x % 64 << x % 64;
        while (!bits) bits = exists[++w];
        return w * 64 + countr_zero(bits);
    }

    int previous(int x) const {
        int w = x / 64;
        uint64_t bits = exists[w] & ((1ull << x % 64) - 1);
        while (!bits) bits = exists[--w];
        return w * 64 + 63 - countl_zero(bits);
    }

public:
    MedianFinder() {}

    void addNum(int num) {
        int x = num + LIM;
        ++count[x];
        exists[x / 64] |= 1ull << x % 64;
        if (n++ == 0) {
            low = x;
            return;
        }
        below += x < low;
        int middle = (n - 1) / 2;
        if (below > middle) {
            low = previous(low);
            below -= count[low];
        } else if (below + count[low] <= middle) {
            below += count[low];
            low = next(low);
        }
    }

    double findMedian() const {
        int high = n % 2 == 0 && below + count[low] <= n / 2 ? next(low) : low;
        return (low + high) / 2.0 - LIM;
    }
};
