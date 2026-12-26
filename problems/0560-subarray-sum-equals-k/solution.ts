function subarraySum(nums: number[], k: number): number {
    const counts = new Map<number, number>([[0, 1]]); // how often each prefix sum occurred
    let total = 0, res = 0;
    for (const x of nums) {
        total += x;
        res += counts.get(total - k) ?? 0;
        counts.set(total, (counts.get(total) ?? 0) + 1);
    }
    return res;
}
