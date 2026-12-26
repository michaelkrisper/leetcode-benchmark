// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
class Solution {
public:
    bool isMatch(string_view s, string_view p) {
        array<unsigned, 26> letters{};
        unsigned any = 0, star = 0, bit = 1;  // bit j: part j of the pattern (a letter with its star)
        for (char c : p) {
            if (c == '*') {
                star |= bit >> 1;
                continue;
            }
            (c == '.' ? any : letters[c - 'a']) |= bit;
            bit <<= 1;
        }
        // Starred parts can be skipped: adding star carries a set bit through all following starred parts.
        auto skip = [star](unsigned state) { return state | (((state & star) + star) ^ star); };
        unsigned state = skip(1);
        for (char c : s) {
            unsigned hit = state & (letters[c - 'a'] | any);
            state = skip((hit & star) | (hit & ~star) << 1);
        }
        return state & bit;
    }
};
