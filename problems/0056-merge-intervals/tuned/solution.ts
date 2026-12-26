// @algo No sorting: an array of all 10001 starts remembers the furthest end, then one pass. The intervals are stored one after the other
// @in intervals Int32Array = Int32Array.from($.flat())
// @out = toRows($)
const reach = new Int16Array(10001), res = new Int32Array(20002);

/** Start and end alternate in both arrays. */
function merge(intervals: Int32Array): Int32Array {
    reach.fill(-1); // furthest end of the intervals with this start, -1 = none
    for (let i = 0; i < intervals.length; i += 2) {
        const start = intervals[i], end = intervals[i + 1];
        if (end > reach[start]) reach[start] = end;
    }
    let size = 0;
    for (let start = 0, last = -1; start < reach.length; start++) {
        const end = reach[start];
        if (end <= last) continue; // none or covered
        if (start > last) {
            res[size] = start;
            size += 2;
        }
        res[size - 1] = last = end;
    }
    return res.slice(0, size);
}

function toRows(pairs: Int32Array): number[][] {
    const rows: number[][] = [];
    for (let i = 0; i < pairs.length; i += 2) rows.push([pairs[i], pairs[i + 1]]);
    return rows;
}
