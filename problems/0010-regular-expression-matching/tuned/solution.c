// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
bool isMatch(char* s, char* p) {
    unsigned letters[26] = {0}, any = 0, star = 0, bit = 1;  // bit j: part j of the pattern (a letter with its star)
    for (; *p; p++) {
        if (*p == '*') {
            star |= bit >> 1;
            continue;
        }
        if (*p == '.') any |= bit;
        else letters[*p - 'a'] |= bit;
        bit <<= 1;
    }
    // Starred parts can be skipped: adding star carries a set bit through all following starred parts.
    unsigned state = 1 | ((1 & star) + star) ^ star;
    for (; *s; s++) {
        unsigned hit = state & (letters[*s - 'a'] | any);
        state = (hit & star) | (hit & ~star) << 1;
        state |= ((state & star) + star) ^ star;
    }
    return state & bit;
}
