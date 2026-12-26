// @algo Tree as an array with indices instead of pointers (parents before children): first the depth of every node and the size of every level, then every value goes directly to its place; all levels are stored one after the other in one array
// @in root = lc::flat($)
// @out = toLists($)
struct Levels {
    vector<int> vals;  // all levels one after the other
    vector<int> ends;  // end of each level
};

vector<vector<int>> toLists(const Levels& l) {
    vector<vector<int>> out;
    for (int start = 0; int end : l.ends) out.emplace_back(l.vals.begin() + exchange(start, end), l.vals.begin() + end);
    return out;
}

class Solution {
public:
    Levels levelOrder(span<const lc::FlatNode> tree) {
        array<unsigned short, 2001> depth;  // 0 = no node
        array<int, 2002> start{};
        int levels = 0;
        depth[1] = 0;
        for (size_t i = 1; i < tree.size(); ++i) {
            int d = depth[i] + 1;
            ++start[d];
            levels = max(levels, d);
            depth[tree[i].left] = depth[tree[i].right] = d;
        }
        partial_sum(start.begin(), start.begin() + levels + 1, start.begin());
        Levels res{vector<int>(tree.size() - 1), vector<int>(start.begin() + 1, start.begin() + levels + 1)};
        for (size_t i = 1; i < tree.size(); ++i) res.vals[start[depth[i]]++] = tree[i].val;
        return res;
    }
};
