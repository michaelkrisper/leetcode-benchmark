typedef struct {
    char*** rows;
    int* sizes;
    int count, cap;
} Result;

// ends[0..depth) are the end positions of the pieces chosen so far
static void extend(const char* s, int n, const bool* pal, int start, int* ends, int depth, Result* res) {
    if (start == n) {
        char** row = malloc(depth * sizeof(char*));
        for (int k = 0, from = 0; k < depth; from = ends[k++]) row[k] = strndup(s + from, ends[k] - from);
        if (res->count == res->cap) {
            res->cap *= 2;
            res->rows = realloc(res->rows, res->cap * sizeof(char**));
            res->sizes = realloc(res->sizes, res->cap * sizeof(int));
        }
        res->rows[res->count] = row;
        res->sizes[res->count++] = depth;
        return;
    }
    for (int end = start; end < n; end++) {
        if (!pal[start * n + end]) continue;
        ends[depth] = end + 1;
        extend(s, n, pal, end + 1, ends, depth + 1, res);
    }
}

/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned as *returnColumnSizes array.
 * Note: Both returned array and *columnSizes array must be malloced, assume caller calls free().
 */
char*** partition(char* s, int* returnSize, int** returnColumnSizes) {
    int n = strlen(s);
    bool pal[n * n];
    for (int i = n - 1; i >= 0; i--) {
        for (int j = i; j < n; j++) {
            pal[i * n + j] = s[i] == s[j] && (j - i < 2 || pal[(i + 1) * n + j - 1]);
        }
    }
    Result res = {malloc(16 * sizeof(char**)), malloc(16 * sizeof(int)), 0, 16};
    int ends[n];
    extend(s, n, pal, 0, ends, 0, &res);
    *returnSize = res.count;
    *returnColumnSizes = res.sizes;
    return res.rows;
}
