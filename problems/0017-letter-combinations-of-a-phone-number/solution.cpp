class Solution {
    static constexpr const char* KEYS[] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    void extend(const string& digits, string& prefix, vector<string>& res) {
        if (prefix.size() == digits.size()) {
            res.push_back(prefix);
            return;
        }
        for (const char* c = KEYS[digits[prefix.size()] - '0']; *c; ++c) {
            prefix.push_back(*c);
            extend(digits, prefix, res);
            prefix.pop_back();
        }
    }

public:
    vector<string> letterCombinations(string digits) {
        vector<string> res;
        string prefix;
        if (!digits.empty()) extend(digits, prefix, res);
        return res;
    }
};
