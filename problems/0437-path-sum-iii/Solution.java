class Solution {
    private record Visit(TreeNode node, long sum) {}

    public int pathSum(TreeNode root, int targetSum) {
        int res = 0;
        var counts = new HashMap<Long, Integer>(); // sums of the paths from the root to the ancestors
        counts.put(0L, 1);
        var stack = new ArrayDeque<Visit>();
        if (root != null) stack.push(new Visit(root, 0));
        while (!stack.isEmpty()) {
            var visit = stack.pop();
            var node = visit.node;
            if (node == null) { // marker: subtree of the node with this sum is done
                counts.merge(visit.sum, -1, Integer::sum);
                continue;
            }
            long sum = visit.sum + node.val;
            res += counts.getOrDefault(sum - targetSum, 0);
            counts.merge(sum, 1, Integer::sum);
            stack.push(new Visit(null, sum));
            if (node.left != null) stack.push(new Visit(node.left, sum));
            if (node.right != null) stack.push(new Visit(node.right, sum));
        }
        return res;
    }
}
