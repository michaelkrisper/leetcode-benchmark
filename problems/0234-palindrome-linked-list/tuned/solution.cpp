// @algo The list as one array: compares both ends without waiting for the next pointer (cache misses), no early exit, so SIMD applies
// @in head = lc::values($)
class Solution {
public:
    bool isPalindrome(span<const int> list) {
        int differences = 0;
        for (size_t i = 0; i < list.size() / 2; ++i) differences |= list[i] ^ list[list.size() - 1 - i];
        return !differences;
    }
};
