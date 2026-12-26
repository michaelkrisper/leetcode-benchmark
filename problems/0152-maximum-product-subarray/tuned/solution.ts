// @algo Runs from both ends in one loop: the best product always starts or ends at a border or a zero; no branches
// @in nums Int32Array = Int32Array.from($)
function maxProduct(nums: Int32Array): number {
    let left = 1, right = 1, best = nums[0]; // products since the last zero from both ends
    for (let i = 0, j = nums.length - 1; j >= 0; i++, j--) {
        left = Math.imul(left, nums[i]);
        right = Math.imul(right, nums[j]);
        if (left > best) best = left;
        if (right > best) best = right;
        if (left === 0) left = 1;
        if (right === 0) right = 1;
    }
    return best;
}
