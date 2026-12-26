// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
class Solution {
    array<unsigned char, 20001> kinds;  // of the open brackets; starts in the middle, bad input can also go down

public:
    bool isValid(string_view s) {
        unsigned char* top = &kinds[10000];
        bool bad = false;
        top[-1] = 0;
        for (char c : s) {
            int kind = c >> 4, closing = (c + 1) >> 1 & 1;  // same kind for both brackets of a pair
            *top = kind;
            bad |= closing & (top[-1] != kind);
            top += 1 - 2 * closing;
        }
        return !bad && top == &kinds[10000];
    }
};
