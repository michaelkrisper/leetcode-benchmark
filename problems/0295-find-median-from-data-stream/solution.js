// binary min-heap in an array
function heapPush(heap, x) {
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

function heapPop(heap) {
    const top = heap[0], x = heap.pop(), n = heap.length;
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

var MedianFinder = function () {
    this.small = []; // smaller half (negated: largest on top), at most one element more
    this.large = []; // larger half
};

/**
 * @param {number} num
 * @return {void}
 */
MedianFinder.prototype.addNum = function (num) {
    heapPush(this.small, -num);
    heapPush(this.large, -heapPop(this.small));
    if (this.large.length > this.small.length) heapPush(this.small, -heapPop(this.large));
};

/**
 * @return {number}
 */
MedianFinder.prototype.findMedian = function () {
    if (this.small.length > this.large.length) return -this.small[0];
    return (this.large[0] - this.small[0]) / 2;
};
