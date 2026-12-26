// binary min-heap in an array
function heapPush(heap: number[], x: number): void {
    let i = heap.length;
    heap.push(x);
    while (i > 0) {
        const parent = (i - 1) >> 1;
        if (heap[parent] <= x) break;
        heap[i] = heap[parent];
        i = parent;
    }
    heap[i] = x;
}

function heapPop(heap: number[]): number {
    const top = heap[0], x = heap.pop()!, n = heap.length;
    if (n === 0) return top;
    let i = 0;
    for (let child = 1; child < n; child = 2 * i + 1) {
        if (child + 1 < n && heap[child + 1] < heap[child]) child++;
        if (heap[child] >= x) break;
        heap[i] = heap[child];
        i = child;
    }
    heap[i] = x;
    return top;
}

class MedianFinder {
    private small: number[] = []; // smaller half (negated: largest on top), at most one element more
    private large: number[] = []; // larger half

    constructor() {}

    addNum(num: number): void {
        heapPush(this.small, -num);
        heapPush(this.large, -heapPop(this.small));
        if (this.large.length > this.small.length) heapPush(this.small, -heapPop(this.large));
    }

    findMedian(): number {
        if (this.small.length > this.large.length) return -this.small[0];
        return (this.large[0] - this.small[0]) / 2;
    }
}
