// @algo All rows in one single array instead of 30 separate ones
// @out = toRows($)

/** Row i starts at i * (i + 1) / 2. */
function generate(numRows) {
    const cells = new Int32Array(numRows * (numRows + 1) / 2);
    for (let i = 0, at = 0; i < numRows; at += ++i) {
        cells[at] = cells[at + i] = 1;
        for (let j = at + 1; j < at + i; j++) cells[j] = cells[j - i - 1] + cells[j - i];
    }
    return cells;
}

function toRows(cells) {
    const rows = [];
    for (let at = 0; at < cells.length; at += rows.length) rows.push([...cells.subarray(at, at + rows.length + 1)]);
    return rows;
}
