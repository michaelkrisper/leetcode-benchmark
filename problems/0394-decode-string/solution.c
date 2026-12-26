static char* reserve(char* buf, int* cap, int need) {
    if (need <= *cap) return buf;
    while (*cap < need) *cap *= 2;
    return realloc(buf, *cap);
}

char* decodeString(char* s) {
    int cap = 64, len = 0;
    char* out = malloc(cap);
    int n = strlen(s);
    int starts[n], counts[n];  // open groups: start in out, repeat count
    int depth = 0, count = 0;
    for (int i = 0; i < n; i++) {
        if (isdigit((unsigned char)s[i])) {
            count = 10 * count + (s[i] - '0');
        } else if (s[i] == '[') {
            starts[depth] = len;
            counts[depth++] = count;
            count = 0;
        } else if (s[i] == ']') {
            int start = starts[--depth];
            int size = len - start;
            int end = start + size * counts[depth];
            out = reserve(out, &cap, end);
            for (; len < end; len += size) memcpy(out + len, out + start, size);
        } else {
            out = reserve(out, &cap, len + 1);
            out[len++] = s[i];
        }
    }
    out = reserve(out, &cap, len + 1);
    out[len] = '\0';
    return out;
}
