int numSquares(int n) {
    int* count = malloc((n + 1) * sizeof(int));
    count[0] = 0;
    for (int i = 1; i <= n; i++) {
        int best = i;
        for (int j = 1; j * j <= i; j++) {
            if (count[i - j * j] < best) best = count[i - j * j];
        }
        count[i] = best + 1;
    }
    int res = count[n];
    free(count);
    return res;
}
