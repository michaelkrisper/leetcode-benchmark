// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the heights of both children are already known; no recursion
// @in root Int32Array[] = __lc.flat($)
const height = new Int32Array(10001); // height[0] = 0: no node

function diameterOfBinaryTree(tree: Int32Array[]): number {
    const [, left, right] = tree;
    let best = 0;
    for (let i = left.length - 1; i > 0; i--) {
        const l = height[left[i]], r = height[right[i]];
        height[i] = (l > r ? l : r) + 1;
        if (l + r > best) best = l + r;
    }
    return best;
}
