function sortedArrayToBST(nums: number[]): TreeNode | null {
    const build = (lo: number, hi: number): TreeNode | null => {
        if (lo === hi) return null;
        const mid = (lo + hi) >> 1;
        return new TreeNode(nums[mid], build(lo, mid), build(mid + 1, hi));
    };
    return build(0, nums.length);
}
