// @algo Tree as an array with indices instead of pointers (parents before children): sizes of the subtrees from back to front, which give the position of every value; no stack, no branches
// @in root Int32Array[] = __lc.flat($)
const size = new Int32Array(101), start = new Int32Array(101); // nodes in the subtree, position of its first value

function inorderTraversal(tree: Int32Array[]): number[] {
    const val = tree[0], left = tree[1], right = tree[2];
    const res: number[] = new Array(val.length - 1); // for 100 numbers cheaper than a typed array
    size[0] = start[1] = 0; // 0 = no node
    for (let i = val.length - 1; i > 0; i--) size[i] = size[left[i]] + size[right[i]] + 1;
    for (let i = 1; i < val.length; i++) {
        const first = start[i], at = first + size[left[i]];
        res[at] = val[i];
        start[left[i]] = first;
        start[right[i]] = at + 1;
    }
    return res;
}
