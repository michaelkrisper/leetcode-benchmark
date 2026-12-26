function lengthOfLIS(nums: number[]): number {
    const tails: number[] = []; // tails[i] = smallest end of an increasing subsequence of length i + 1
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        let lo = 0, hi = tails.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (tails[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        if (lo === tails.length) tails.push(x);
        else tails[lo] = x;
    }
    return tails.length;
}
