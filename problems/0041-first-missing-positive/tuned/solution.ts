// @algo Ticks off existing numbers in a byte array instead of moving them around; the first free byte is the answer
// @in nums Int32Array = Int32Array.from($)
function firstMissingPositive(nums: Int32Array): number {
    const n = nums.length, seen = new Uint8Array(n + 3);
    for (let i = 0; i < n; i++) {
        const x = nums[i];
        if (x > 0 && x <= n) seen[x] = 1;
    }
    let x = 1;
    while (seen[x] === 1) x++;
    return x;
}
