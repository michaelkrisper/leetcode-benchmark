function moveZeroes(nums: number[]): void {
    let pos = 0; // where the next non-zero element goes
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] !== 0) {
            const x = nums[i];
            nums[i] = nums[pos];
            nums[pos++] = x;
        }
    }
}
