// @algo Van Herk: maxima per block of length k from the left and the right, each window is the maximum of two values; no queue
// @in nums Int32Array = Int32Array.from($)
// @out = Array.from($)
function maxSlidingWindow(nums: Int32Array, k: number): Int32Array {
    const n = nums.length, windows = n - k + 1;
    const res = new Int32Array(n); // first the maximum from here to the end of the block of length k
    for (let start = 0; start < n; start += k) {
        let max = -10000;
        for (let i = Math.min(start + k, n) - 1; i >= start; i--) res[i] = max = Math.max(max, nums[i]);
    }
    for (let start = 0; start < windows; start += k) {
        let max = -10000; // maximum of the next block up to the end of the window
        const end = Math.min(start + k, windows);
        for (let i = start + 1; i < end; i++) {
            max = Math.max(max, nums[i + k - 1]);
            res[i] = Math.max(res[i], max);
        }
    }
    return res.slice(0, windows);
}
