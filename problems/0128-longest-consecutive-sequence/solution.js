/**
 * @param {number[]} nums
 * @return {number}
 */
var longestConsecutive = function (nums) {
    const seen = new Set(nums);
    let best = 0;
    for (const x of seen) {
        if (seen.has(x - 1)) continue; // not the start of a run
        let end = x + 1;
        while (seen.has(end)) end++;
        best = Math.max(best, end - x);
    }
    return best;
};
