// @algo The window never grows again once a valid one was found: it slides with the best length and only shrinks. The jumps become predictable, the counters work without jumps
char* minWindow(char* s, char* t) {
    int need[128] = {0};  // letters of t minus letters in the window
    int n = strlen(s), missing = strlen(t), start = 0, left = 0, best = n + 1;
    for (; *t; t++) need[(int)*t]++;
    for (int right = 0; right < n; right++) {
        missing -= need[(int)s[right]]-- > 0;
        if (right - left + 1 >= best) missing += ++need[(int)s[left++]] > 0;
        while (missing == 0) {
            start = left;
            best = right - left + 1;
            missing += ++need[(int)s[left++]] > 0;
        }
    }
    if (best > n) best = 0;
    char* res = malloc(best + 1);
    memcpy(res, s + start, best);
    res[best] = '\0';
    return res;
}
