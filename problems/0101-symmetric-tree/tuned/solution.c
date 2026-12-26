// @algo Tree as an array with indices instead of pointers (parents before children): one pass through the left half, every node knows its mirror node and hands it on to the children
// @in root FlatTree = lc_flat($)
bool isSymmetric(FlatTree tree) {
    unsigned short mirror[1001];  // opposite node; 0 = no node
    FlatNode* at = tree.at;
    int end = at[1].right ? at[1].right : tree.size + 1;  // the left half are the nodes 2..end-1
    int bad = !at[1].left != !at[1].right;
    mirror[at[1].left] = at[1].right;
    for (int i = 2; i < end; i++) {
        FlatNode a = at[i], b = at[mirror[i]];
        bad |= (a.val ^ b.val) | (!a.left != !b.right) | (!a.right != !b.left);
        mirror[a.left] = b.right;
        mirror[a.right] = b.left;
    }
    return !bad;
}
