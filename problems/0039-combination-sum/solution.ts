function combinationSum(candidates: number[], target: number): number[][] {
    candidates.sort((a, b) => a - b);
    const res: number[][] = [];
    const path: number[] = [];
    const extend = (start: number, left: number): void => {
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
}
