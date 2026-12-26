// @algo Jumps like Boyer-Moore: checks only windows longer than the best one so far, from the back, and skips everything up to the first repetition
int lengthOfLongestSubstring(char* s) {
    static int mark[128], id;  // mark[c] == id: c occurs in the part of the window checked so far
    int n = strlen(s), best = 0;
    for (int start = 0; start + best < n && best < 95;) {
        int i = start + best;
        for (id++; i >= start && mark[(int)s[i]] != id; i--) mark[(int)s[i]] = id;
        if (i < start) best++;
        else start = i + 1;
    }
    return best;
}
