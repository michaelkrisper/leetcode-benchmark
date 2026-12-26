function subsets(nums: number[]): number[][] {
    const res: number[][] = [];
    const path: number[] = [];
    const extend = (start: number): void => {
        res.push(path.slice());
        for (let i = start; i < nums.length; i++) {
            path.push(nums[i]);
            extend(i + 1);
            path.pop();
        }
    };
    extend(0);
    return res;
}
