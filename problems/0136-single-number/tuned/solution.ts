// @algo Same as the normal solution: JavaScript has no SIMD, Int32Array and loop unrolling were slower
function singleNumber(nums: number[]): number {
    let res = 0;
    for (let i = 0; i < nums.length; i++) res ^= nums[i];
    return res;
}
