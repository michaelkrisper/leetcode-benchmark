// @algo Matrix as one flat array; instead of four borders only the step and the length of the next run
// @in matrix Grid = toGrid($)
type Grid = { cells: Int32Array; rows: number; cols: number };

function spiralOrder(m: Grid): number[] {
    const cells = m.cells, res: number[] = new Array(cells.length);
    let along = m.cols, down = m.rows - 1, at = -1, n = 0;
    for (let d = 1; along > 0; d = -d) {
        for (const end = n + along; n < end; n++) res[n] = cells[at += d];
        along--;
        if (down === 0) break;
        for (const end = n + down, step = d * m.cols; n < end; n++) res[n] = cells[at += step];
        down--;
    }
    return res;
}

function toGrid(rows: number[][]): Grid {
    return { cells: Int32Array.from(rows.flat()), rows: rows.length, cols: rows[0].length };
}
