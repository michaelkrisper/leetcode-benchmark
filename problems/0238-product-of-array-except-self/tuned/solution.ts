// @algo Two runs towards each other in one loop, the CPU computes both product chains in parallel; typed arrays and Math.imul
// @in nums Int32Array = Int32Array.from($)
// @out = Array.from($)
function productExceptSelf(nums: Int32Array): Int32Array {
    const res = new Int32Array(nums.length);
    let left = 1, right = 1, i = 0, j = nums.length - 1; // products of all numbers before i and after j
    for (; i < j; i++, j--) {
        res[i] = left;
        res[j] = right;
        left = Math.imul(left, nums[i]);
        right = Math.imul(right, nums[j]);
    }
    if (i === j) {
        res[i] = Math.imul(left, right);
        left = Math.imul(left, nums[i]);
        right = Math.imul(right, nums[i++]);
        j--;
    }
    for (; j >= 0; i++, j--) {
        res[i] = Math.imul(res[i], left);
        res[j] = Math.imul(res[j], right);
        left = Math.imul(left, nums[i]);
        right = Math.imul(right, nums[j]);
    }
    return res;
}
