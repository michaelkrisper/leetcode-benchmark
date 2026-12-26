function permute(nums: number[]): number[][] {
    const res: number[][] = [];
    const swap = (a: number, b: number): void => {
        const t = nums[a];
        nums[a] = nums[b];
        nums[b] = t;
    };
    const place = (pos: number): void => {
        if (pos === nums.length) {
            res.push(nums.slice());
            return;
        }
        for (let i = pos; i < nums.length; i++) {
            swap(pos, i);
            place(pos + 1);
            swap(pos, i);
        }
    };
    place(0);
    return res;
}
