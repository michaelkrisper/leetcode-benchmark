// @algo Copies the values to an array, sorts it with a radix sort and writes them back to the nodes instead of relinking pointers
const LIMIT = 100000;
const vals = new Int32Array(50000), sorted = new Int32Array(50000), at = new Int32Array(513); // kept between calls

function sortList(head: ListNode | null): ListNode | null {
    let n = 0;
    for (let node = head; node !== null; node = node.next) vals[n++] = node.val + LIMIT; // below 2^18
    sortBy(vals, sorted, n, 0);
    sortBy(sorted, vals, n, 9);
    n = 0;
    for (let node = head; node !== null; node = node.next) node.val = vals[n++] - LIMIT;
    return head;
}

function sortBy(from: Int32Array, to: Int32Array, n: number, shift: number) {
    at.fill(0);
    for (let i = 0; i < n; i++) at[(from[i] >>> shift & 511) + 1]++;
    for (let v = 1; v < 512; v++) at[v] += at[v - 1];
    for (let i = 0; i < n; i++) to[at[from[i] >>> shift & 511]++] = from[i];
}
