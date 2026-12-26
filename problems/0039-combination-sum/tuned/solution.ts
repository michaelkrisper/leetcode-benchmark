// @algo Candidates and reachable sums as bit masks: only branches that are sure to work out, no dead ends; the result has fixed rows of 24 bytes
// @out = toLists($)
const reach = new Uint8Array(41 * 41); // reach[41 * c + s]: s is a sum of candidates >= c
const found = new Int32Array(6 * 150), path = new Int32Array(6);
const following = new Int32Array(42), pathBytes = new Int8Array(path.buffer); // following[c]: next candidate after c

/** 24 bytes per combination: size, then the values. */
function combinationSum(candidates: number[], target: number): Int8Array {
    following.fill(0);
    for (const c of candidates) if (c <= target) following[c] = 1;
    let last = 0; // the smallest candidate so far, 0 = none
    for (let c = target; c > 1; c--) {
        if (following[c] === 0) continue;
        following[c] = last;
        for (let s = 0; s <= target; s++) {
            const without = last > 0 ? reach[41 * last + s] : +(s === 0);
            reach[41 * c + s] = without | (s >= c ? reach[41 * c + s - c] : 0);
        }
        last = c;
    }
    const end = extend(0, 1, last, target);
    return new Int8Array(found.slice(0, end).buffer);
}

function extend(end: number, at: number, c: number, left: number): number {
    for (; c > 0 && reach[41 * c + left] === 1; c = following[c]) {
        if (reach[41 * c + left - c] === 0) continue;
        pathBytes[at] = c;
        if (left === c) {
            pathBytes[0] = at;
            for (let k = 0; k < 6; k++) found[end + k] = path[k];
            end += 6;
        } else {
            end = extend(end, at + 1, c, left - c);
        }
    }
    return end;
}

function toLists(combos: Int8Array): number[][] {
    return Array.from({ length: combos.length / 24 }, (_, i) => Array.from(combos.subarray(24 * i + 1, 24 * i + 1 + combos[24 * i])));
}
