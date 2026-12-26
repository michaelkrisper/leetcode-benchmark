// @algo Counts the three values without branches and refills the array instead of swapping elements
function sortColors(nums: number[]): void {
    let ones = 0, twos = 0;
    for (let i = 0; i < nums.length; i++) {
        ones += nums[i] & 1;
        twos += nums[i] >> 1;
    }
    const zeros = nums.length - ones - twos;
    let i = 0;
    for (; i < zeros; i++) nums[i] = 0;
    for (; i < zeros + ones; i++) nums[i] = 1;
    for (; i < nums.length; i++) nums[i] = 2;
}
