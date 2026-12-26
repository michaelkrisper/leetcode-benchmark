// @algo Tree as an array with indices instead of pointers (parents before children): one pass through the left half, every node knows its mirror node and hands it on to the children
// @in root = lc::flat($)
class Solution {
public:
    bool isSymmetric(span<const lc::FlatNode> tree) {
        array<unsigned short, 1001> mirror;  // opposite node; 0 = no node
        lc::FlatNode root = tree[1];
        size_t end = root.right ? root.right : tree.size();  // the left half are the nodes 2..end-1
        int bad = !root.left != !root.right;
        mirror[root.left] = root.right;
        for (size_t i = 2; i < end; ++i) {
            lc::FlatNode a = tree[i], b = tree[mirror[i]];
            bad |= (a.val ^ b.val) | (!a.left != !b.right) | (!a.right != !b.left);
            mirror[a.left] = b.right;
            mirror[a.right] = b.left;
        }
        return !bad;
    }
};
