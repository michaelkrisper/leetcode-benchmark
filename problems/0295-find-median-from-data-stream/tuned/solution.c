// @algo No heap: counts every value (the range is known) and moves the median by at most one value; a bit set finds the next existing value
enum { LIM = 100000, SIZE = 2 * LIM + 1 };

typedef struct {
    uint16_t count[SIZE];  // of each number + LIM
    uint64_t exists[SIZE / 64 + 1];
    int n, low, below;  // low: lower median, below: how many numbers are smaller
} MedianFinder;

MedianFinder* medianFinderCreate() {
    return calloc(1, sizeof(MedianFinder));
}

static int next(const MedianFinder* m, int x) {
    int w = ++x / 64;
    uint64_t bits = m->exists[w] >> x % 64 << x % 64;
    while (!bits) bits = m->exists[++w];
    return w * 64 + __builtin_ctzll(bits);
}

static int previous(const MedianFinder* m, int x) {
    int w = x / 64;
    uint64_t bits = m->exists[w] & ((1ull << x % 64) - 1);
    while (!bits) bits = m->exists[--w];
    return w * 64 + 63 - __builtin_clzll(bits);
}

void medianFinderAddNum(MedianFinder* obj, int num) {
    int x = num + LIM;
    obj->count[x]++;
    obj->exists[x / 64] |= 1ull << x % 64;
    if (obj->n++ == 0) {
        obj->low = x;
        return;
    }
    obj->below += x < obj->low;
    int middle = (obj->n - 1) / 2;
    if (obj->below > middle) {
        obj->low = previous(obj, obj->low);
        obj->below -= obj->count[obj->low];
    } else if (obj->below + obj->count[obj->low] <= middle) {
        obj->below += obj->count[obj->low];
        obj->low = next(obj, obj->low);
    }
}

double medianFinderFindMedian(MedianFinder* obj) {
    int low = obj->low, high = low;
    if (obj->n % 2 == 0 && obj->below + obj->count[low] <= obj->n / 2) high = next(obj, low);
    return (low + high) / 2.0 - LIM;
}

void medianFinderFree(MedianFinder* obj) {
    free(obj);
}
