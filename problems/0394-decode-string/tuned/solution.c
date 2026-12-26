// @algo Length computed in advance, groups are repeated by doubling directly in the result: every character is written only once
typedef struct {
    int start, times;
} Group;

static int decodedLength(const char* s) {
    Group open[16];
    int depth = 0, count = 0, len = 0;
    for (; *s; s++) {
        if (*s >= 'a') {
            len++;
        } else if (*s <= '9') {
            count = 10 * count + (*s - '0');
        } else if (*s == '[') {
            open[depth++] = (Group){len, count};
            count = 0;
        } else {
            Group g = open[--depth];
            len = g.start + (len - g.start) * g.times;
        }
    }
    return len;
}

char* decodeString(char* s) {
    char* out = malloc(decodedLength(s) + 1);
    char* end = out;
    Group open[16];
    int depth = 0, count = 0;
    for (; *s; s++) {
        if (*s >= 'a') {
            *end++ = *s;
        } else if (*s <= '9') {
            count = 10 * count + (*s - '0');
        } else if (*s == '[') {
            open[depth++] = (Group){end - out, count};
            count = 0;
        } else {
            Group g = open[--depth];
            char* start = out + g.start;
            size_t have = end - start, all = have * g.times;
            for (size_t n; have < all; have += n) {
                n = have < all - have ? have : all - have;
                memcpy(start + have, start, n);
            }
            end = start + all;
        }
    }
    *end = '\0';
    return out;
}
