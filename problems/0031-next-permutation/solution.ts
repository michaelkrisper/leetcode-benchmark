function nextPermutation(nums: number[]): void {
    const swap = (a: number, b: number): void => {
        const t = nums[a];
        nums[a] = nums[b];
        nums[b] = t;
    };
    let i = nums.length - 1;
    while (i > 0 && nums[i - 1] >= nums[i]) i--;
    if (i > 0) {
        let j = nums.length - 1;
        while (nums[j] <= nums[i - 1]) j--;
        swap(i - 1, j);
    }
    for (let lo = i, hi = nums.length - 1; lo < hi; lo++, hi--) swap(lo, hi);
}
