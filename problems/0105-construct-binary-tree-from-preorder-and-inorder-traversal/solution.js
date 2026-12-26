/**
 * @param {number[]} preorder
 * @param {number[]} inorder
 * @return {TreeNode}
 */
var buildTree = function (preorder, inorder) {
    const root = new TreeNode(preorder[0]);
    const stack = [root]; // nodes whose right subtree is still open
    let j = 0;
    for (let i = 1; i < preorder.length; i++) {
        const node = new TreeNode(preorder[i]);
        let parent = stack[stack.length - 1];
        if (parent.val !== inorder[j]) {
            parent.left = node;
        } else {
            while (stack.length > 0 && stack[stack.length - 1].val === inorder[j]) {
                parent = stack.pop();
                j++;
            }
            parent.right = node;
        }
        stack.push(node);
    }
    return root;
};
