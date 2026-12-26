// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out = toStrings($)
struct Words {
    vector<uint32_t> words;  // four characters each, the first len count
    size_t len;
};

vector<string> toStrings(const Words& w) {
    vector<string> out;
    for (const uint32_t& word : w.words) out.emplace_back((const char*)&word, w.len);
    return out;
}

class Solution {
public:
    Words letterCombinations(string_view digits) {
        static constexpr array<string_view, 8> KEYS{"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
        size_t total = !digits.empty(), size = 1;
        for (char d : digits) total *= KEYS[d - '2'].size();
        Words res{vector<uint32_t>(total), digits.size()};
        for (size_t i = 0; i < digits.size(); ++i) {
            string_view keys = KEYS[digits[i] - '2'];
            for (size_t k = keys.size(); k-- > 0;) {
                uint32_t letter = (uint32_t)keys[k] << 8 * i, *from = res.words.data(), *to = from + k * size;
                for (size_t j = 0; j < size; ++j) to[j] = from[j] | letter;
            }
            size *= keys.size();
        }
        return res;
    }
};
