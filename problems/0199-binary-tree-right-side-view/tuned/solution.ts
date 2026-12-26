// @algo Tree as an array with indices instead of pointers (parents before children): one pass from left to right; the last node of every depth overwrites the ones before
// @in root Int32Array[] = __lc.flat($)
const depth = new Int32Array(101); // 0 = no node

function rightSideView(tree: Int32Array[]): number[] {
    const [val, left, right] = tree;
    const view: number[] = [];
    depth[1] = 0;
    for (let i = 1; i < val.length; i++) {
        const d = depth[i];
        if (d === view.length) view.push(0);
        view[d] = val[i];
        depth[left[i]] = d + 1;
        depth[right[i]] = d + 1;
    }
    return view;
}
