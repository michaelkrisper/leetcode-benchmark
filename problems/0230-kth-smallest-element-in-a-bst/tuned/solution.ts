// @algo Tree as an array with indices instead of pointers (parents before children): from back to front the size of every subtree, then a single descent to the k-th value
// @in root Int32Array[] = __lc.flat($)
const size = new Int32Array(10001); // nodes in the subtree; size[0] = 0: no node

function kthSmallest(tree: Int32Array[], k: number): number {
    const [val, left, right] = tree;
    for (let i = val.length - 1; i > 0; i--) size[i] = size[left[i]] + size[right[i]] + 1;
    for (let i = 1; ; ) {
        const smaller = size[left[i]];
        if (k === smaller + 1) return val[i];
        if (k <= smaller) {
            i = left[i];
        } else {
            k -= smaller + 1;
            i = right[i];
        }
    }
}
