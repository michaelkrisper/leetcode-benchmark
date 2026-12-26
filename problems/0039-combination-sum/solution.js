/**
 * @param {number[]} candidates
 * @param {number} target
 * @return {number[][]}
 */
var combinationSum = function (candidates, target) {
    candidates.sort((a, b) => a - b);
    const res = [];
    const path = [];
    const extend = (start, left) => {
        if (left === 0) {
            res.push(path.slice());
            return;
        }
        for (let i = start; i < candidates.length && candidates[i] <= left; i++) {
            path.push(candidates[i]);
            extend(i, left - candidates[i]);
            path.pop();
        }
    };
    extend(0, target);
    return res;
};
