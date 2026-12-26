class Solution {
    void extend(const string& s, const vector<vector<bool>>& pal, size_t start, vector<string>& path,
                vector<vector<string>>& res) {
        if (start == s.size()) {
            res.push_back(path);
            return;
        }
        for (size_t end = start; end < s.size(); ++end) {
            if (!pal[start][end]) continue;
            path.push_back(s.substr(start, end + 1 - start));
            extend(s, pal, end + 1, path, res);
            path.pop_back();
        }
    }

public:
    vector<vector<string>> partition(string s) {
        int n = s.size();
        vector<vector<bool>> pal(n, vector<bool>(n));
        for (int i = n - 1; i >= 0; --i) {
            for (int j = i; j < n; ++j) pal[i][j] = s[i] == s[j] && (j - i < 2 || pal[i + 1][j - 1]);
        }
        vector<vector<string>> res;
        vector<string> path;
        extend(s, pal, 0, path, res);
        return res;
    }
};
