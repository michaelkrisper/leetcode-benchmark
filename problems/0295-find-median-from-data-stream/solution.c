// binary min-heap
typedef struct {
    int* data;
    int size, cap;
} Heap;

static void heapPush(Heap* h, int x) {
    if (h->size == h->cap) {
        h->cap = h->cap ? 2 * h->cap : 16;
        h->data = realloc(h->data, h->cap * sizeof(int));
    }
    int i = h->size++;
    while (i > 0) {
        int parent = (i - 1) / 2;
        if (h->data[parent] <= x) break;
        h->data[i] = h->data[parent];
        i = parent;
    }
    h->data[i] = x;
}

static int heapPop(Heap* h) {
    int top = h->data[0];
    int x = h->data[--h->size];
    int i = 0;
    for (int child = 1; child < h->size; child = 2 * i + 1) {
        if (child + 1 < h->size && h->data[child + 1] < h->data[child]) child++;
        if (h->data[child] >= x) break;
        h->data[i] = h->data[child];
        i = child;
    }
    h->data[i] = x;
    return top;
}

typedef struct {
    Heap small;  // smaller half (negated: largest on top), at most one element more
    Heap large;  // larger half
} MedianFinder;

MedianFinder* medianFinderCreate() {
    return calloc(1, sizeof(MedianFinder));
}

void medianFinderAddNum(MedianFinder* obj, int num) {
    heapPush(&obj->small, -num);
    heapPush(&obj->large, -heapPop(&obj->small));
    if (obj->large.size > obj->small.size) heapPush(&obj->small, -heapPop(&obj->large));
}

double medianFinderFindMedian(MedianFinder* obj) {
    if (obj->small.size > obj->large.size) return -obj->small.data[0];
    return (obj->large.data[0] - obj->small.data[0]) / 2.0;
}

void medianFinderFree(MedianFinder* obj) {
    free(obj->small.data);
    free(obj->large.data);
    free(obj);
}
