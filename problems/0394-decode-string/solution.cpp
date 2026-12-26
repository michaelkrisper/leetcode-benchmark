class Solution {
public:
    string decodeString(string s) {
        string out;
        vector<pair<size_t, int>> openGroups;  // (start in out, repeat count)
        int count = 0;
        for (char c : s) {
            if (isdigit(c)) {
                count = 10 * count + (c - '0');
            } else if (c == '[') {
                openGroups.emplace_back(out.size(), count);
                count = 0;
            } else if (c == ']') {
                auto [start, times] = openGroups.back();
                openGroups.pop_back();
                string group = out.substr(start);
                for (int i = 1; i < times; ++i) out += group;
            } else {
                out += c;
            }
        }
        return out;
    }
};
