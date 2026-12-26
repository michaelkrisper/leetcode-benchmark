function topKFrequent(nums: number[], k: number): number[] {
    const counts = new Map<number, number>();
    for (const x of nums) counts.set(x, (counts.get(x) ?? 0) + 1);
    const buckets: number[][] = new Array(nums.length + 1); // values by frequency
    for (const [x, count] of counts) (buckets[count] ??= []).push(x);
    const res: number[] = [];
    for (let count = nums.length; res.length < k; count--) {
        if (buckets[count]) res.push(...buckets[count]);
    }
    return res;
}
