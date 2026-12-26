// @algo Every subset is a fixed row of 16 bytes (size, then the numbers); for each number the whole block is copied once and the number appended in the copy
// @out = toLists($)
/** 16 bytes per subset: size, then the values. */
function subsets(nums: number[]): Int8Array {
    const res = new Int8Array(16 << nums.length);
    let size = 16;
    for (const num of nums) {
        res.copyWithin(size, 0, size);
        for (let i = size; i < 2 * size; i += 16) {
            const n = ++res[i];
            res[i + n] = num;
        }
        size *= 2;
    }
    return res;
}

function toLists(subsets: Int8Array): number[][] {
    return Array.from({ length: subsets.length / 16 }, (_, i) => Array.from(subsets.subarray(16 * i + 1, 16 * i + 1 + subsets[16 * i])));
}
