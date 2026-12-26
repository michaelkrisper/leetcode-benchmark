// @algo Same as the normal solution: copyWithin and copying with a buffer were slower on a plain array
function rotate(nums: number[], k: number): void {
    const reverse = (lo: number, hi: number): void => {
        for (; lo < hi; lo++, hi--) {
            const t = nums[lo];
            nums[lo] = nums[hi];
            nums[hi] = t;
        }
    };
    k %= nums.length;
    reverse(0, nums.length - 1);
    reverse(0, k - 1);
    reverse(k, nums.length - 1);
}
