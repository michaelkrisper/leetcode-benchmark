class Solution {
    void extend(int n, int opened, int closed, string& prefix, vector<string>& res) {
        if (closed == n) {
            res.push_back(prefix);
            return;
        }
        if (opened < n) {
            prefix.push_back('(');
            extend(n, opened + 1, closed, prefix, res);
            prefix.pop_back();
        }
        if (closed < opened) {
            prefix.push_back(')');
            extend(n, opened, closed + 1, prefix, res);
            prefix.pop_back();
        }
    }

public:
    vector<string> generateParenthesis(int n) {
        vector<string> res;
        string prefix;
        extend(n, 0, 0, prefix, res);
        return res;
    }
};
