// @algo Builds the tree as one array with indices in preorder instead of single nodes; one pass with a stack, no search for the root
// @in preorder Int32Array = Int32Array.from($)
// @in inorder Int32Array = Int32Array.from($)
// @out = __lc.tree($)
const stack = new Int32Array(3001); // nodes without a right child yet

/** Returns val, left and right. The preorder walk goes down to the left until it reaches the next value of the inorder walk. */
function buildTree(preorder: Int32Array, inorder: Int32Array): Int32Array[] {
    const n = preorder.length;
    const vals = new Int32Array(n + 1), left = new Int32Array(n + 1), right = new Int32Array(n + 1);
    let top = 0, j = 0;
    vals[0] = -(2 ** 31);
    for (let i = 1; i <= n; i++) {
        let parent = 0;
        while (vals[stack[top]] === inorder[j]) {
            parent = stack[top--];
            j++;
        }
        if (parent > 0) right[parent] = i;
        else left[stack[top]] = i;
        vals[i] = preorder[i - 1];
        stack[++top] = i;
    }
    return [vals, left, right];
}
