int lengthOfLongestSubstring(char* s) {
    int last[128] = {0};  // 1 + last index of each ASCII char = earliest valid window start
    int start = 0, best = 0;
    for (int i = 0; s[i]; i++) {
        unsigned char c = s[i];
        if (last[c] > start) start = last[c];
        last[c] = i + 1;
        if (i + 1 - start > best) best = i + 1 - start;
    }
    return best;
}
