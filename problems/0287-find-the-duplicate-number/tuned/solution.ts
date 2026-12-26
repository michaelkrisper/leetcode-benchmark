// @algo Remembers seen numbers in a bit set (12 KB, fits into the L1 cache) instead of jumping through the array in cycles; needs some memory for that
// @in nums Int32Array = Int32Array.from($)
function findDuplicate(nums: Int32Array): number {
    const seen = new Int32Array((nums.length >> 5) + 1);
    for (let i = 0; ; i++) {
        const x = nums[i], word = seen[x >> 5], bit = 1 << (x & 31);
        if ((word & bit) !== 0) return x;
        seen[x >> 5] = word | bit;
    }
}
