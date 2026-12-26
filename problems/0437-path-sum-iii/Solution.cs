public class Solution
{
    public int PathSum(TreeNode root, int targetSum)
    {
        int res = 0;
        var counts = new Dictionary<long, int> { [0] = 1 };  // sums of the paths from the root to the ancestors
        var stack = new Stack<(TreeNode Node, long Sum)>();
        stack.Push((root, 0));
        while (stack.Count > 0)
        {
            var (node, sum) = stack.Pop();
            if (node == null)  // marker: subtree of the node with this sum is done
            {
                counts[sum] = counts.GetValueOrDefault(sum) - 1;
                continue;
            }
            sum += node.val;
            res += counts.GetValueOrDefault(sum - targetSum);
            counts[sum] = counts.GetValueOrDefault(sum) + 1;
            stack.Push((null, sum));
            if (node.left != null) stack.Push((node.left, sum));
            if (node.right != null) stack.Push((node.right, sum));
        }
        return res;
    }
}
