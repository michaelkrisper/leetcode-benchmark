// @algo Binary search without data-dependent jumps on a typed array
// @in nums Int32Array = Int32Array.from($)
function lengthOfLIS(nums: Int32Array): number {
    const tails = new Int32Array(nums.length + 1).fill(1 << 30); // tails[k]: smallest end of an increasing subsequence of length k + 1
    let size = 0;
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        let at = 0;
        for (let n = size; n > 0; ) { // binary search without a jump that depends on the data
            const half = (n + 1) >> 1;
            at += half & (tails[at + half - 1] - x) >> 31;
            n -= half;
        }
        tails[at] = x;
        if (at === size) size++;
    }
    return size;
}
