// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
const LIM = 100000, SIZE = 2 * LIM + 1;

class MedianFinder {
    private count = new Uint16Array(SIZE); // of each number + LIM
    private exists = new Int32Array((SIZE >> 5) + 1);
    private n = 0;
    private low = 0; // lower median
    private below = 0; // how many numbers are smaller

    addNum(num: number): void {
        const x = num + LIM, count = this.count;
        count[x]++;
        this.exists[x >> 5] |= 1 << (x & 31);
        if (this.n++ === 0) {
            this.low = x;
            return;
        }
        if (x < this.low) this.below++;
        const middle = (this.n - 1) >> 1;
        if (this.below > middle) {
            this.low = previous(this.exists, this.low);
            this.below -= count[this.low];
        } else if (this.below + count[this.low] <= middle) {
            this.below += count[this.low];
            this.low = next(this.exists, this.low);
        }
    }

    findMedian(): number {
        const low = this.low;
        if ((this.n & 1) === 1 || this.below + this.count[low] > this.n >> 1) return low - LIM;
        return (low + next(this.exists, low)) / 2 - LIM;
    }
}

function next(exists: Int32Array, x: number): number {
    let w = ++x >> 5, bits = exists[w] & (-1 << (x & 31));
    while (bits === 0) bits = exists[++w];
    return 32 * w + 31 - Math.clz32(bits & -bits);
}

function previous(exists: Int32Array, x: number): number {
    let w = x >> 5, bits = exists[w] & ((1 << (x & 31)) - 1);
    while (bits === 0) bits = exists[--w];
    return 32 * w + 31 - Math.clz32(bits);
}
