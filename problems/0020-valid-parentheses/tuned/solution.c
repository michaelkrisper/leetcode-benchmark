// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
bool isValid(char* s) {
    static unsigned char kinds[20001];  // of the open brackets; starts in the middle, bad input can also go down
    unsigned char* top = kinds + 10000;
    int bad = 0;
    top[-1] = 0;
    for (; *s; s++) {
        int kind = *s >> 4, closing = (*s + 1) >> 1 & 1;  // same kind for both brackets of a pair
        *top = kind;
        bad |= closing & (top[-1] != kind);
        top += 1 - 2 * closing;
    }
    return !bad && top == kinds + 10000;
}
