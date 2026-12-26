// @algo Does not merge: counts every value (the range is known) and writes them out in order; lists and result are flat arrays instead of nodes
// @in lists = toLists($)
// @out = lc::list($)
struct Lists {
    vector<int> vals;  // all lists one after the other
    vector<int> ends;  // end of each list
};

Lists toLists(const vector<ListNode*>& lists) {
    Lists l;
    for (ListNode* p : lists) {
        for (; p; p = p->next) l.vals.push_back(p->val);
        l.ends.push_back(l.vals.size());
    }
    return l;
}

class Solution {
    static constexpr int LIM = 10000;

public:
    vector<int> mergeKLists(const Lists& lists) {
        array<unsigned short, 2 * LIM + 1> counts{};
        for (int v : lists.vals) ++counts[v + LIM];
        vector<int> res(lists.vals.size() + 2);
        int* to = res.data();
        for (int v = -LIM; v <= LIM; ++v) {
            int count = counts[v + LIM];
            to[0] = to[1] = v;  // most values occur at most twice: no unpredictable loop
            for (int k = 2; k < count; ++k) to[k] = v;
            to += count;
        }
        res.resize(lists.vals.size());
        return res;
    }
};
