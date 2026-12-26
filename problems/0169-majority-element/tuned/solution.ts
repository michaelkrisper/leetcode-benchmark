// @algo Guesses a random element and counts it without branches: two tries are enough on average
// @in nums Int32Array = Int32Array.from($)
function majorityElement(nums: Int32Array): number {
    const n = nums.length;
    for (;;) {
        const x = nums[Math.random() * n | 0];
        let others = 0;
        for (let i = 0; i < n; i++) {
            const d = nums[i] ^ x;
            others += (d | -d) >>> 31; // 1 if different
        }
        if (others < n - (n >> 1)) return x;
    }
}
