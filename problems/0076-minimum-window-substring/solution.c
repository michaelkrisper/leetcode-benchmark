char* minWindow(char* s, char* t) {
    int need[128] = {0};
    int missing = 0;
    for (; *t; t++, missing++) need[(int)*t]++;
    int start = 0, best = INT_MAX;
    int left = 0;
    for (int right = 0; s[right]; right++) {
        if (need[(int)s[right]]-- > 0) missing--;
        while (missing == 0) {
            if (right + 1 - left < best) {
                start = left;
                best = right + 1 - left;
            }
            if (++need[(int)s[left++]] > 0) missing++;
        }
    }
    if (best == INT_MAX) best = 0;
    char* res = malloc(best + 1);
    memcpy(res, s + start, best);
    res[best] = '\0';
    return res;
}
