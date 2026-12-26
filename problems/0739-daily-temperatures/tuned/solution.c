// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
int* dailyTemperatures(int* temperatures, int temperaturesSize, int* returnSize) {
    int day[72];  // next day with each temperature - 30; place 71: no warmer day
    unsigned __int128 warmer = (unsigned __int128)1 << 71;  // temperatures that a day before could be waiting for
    int* res = malloc(temperaturesSize * sizeof(int));
    for (int i = temperaturesSize - 1; i >= 0; i--) {
        int t = temperatures[i] - 30;
        day[71] = i;
        warmer &= ~(unsigned __int128)1 << t;
        uint64_t low = warmer, high = warmer >> 64;
        res[i] = day[low ? __builtin_ctzll(low) : 64 + __builtin_ctzll(high)] - i;
        warmer |= (unsigned __int128)1 << t;
        day[t] = i;
    }
    *returnSize = temperaturesSize;
    return res;
}
