// @algo Board as one flat array with an empty border (no border checks), letters as numbers, visited cells are blocked
const grid = new Int32Array(64); // 8 cells per row with a free border, 0 = blocked
const letters = new Int32Array(16);
let last = 0;

function exist(board: string[][], word: string): boolean {
    grid.fill(0);
    board.forEach((row, r) => row.forEach((letter, c) => grid[8 * r + c + 9] = letter.charCodeAt(0)));
    last = word.length - 1;
    for (let i = 0; i <= last; i++) letters[i] = word.charCodeAt(i);
    for (let at = 9; at < 55; at++) if (grid[at] === letters[0] && walk(at, 0)) return true;
    return false;
}

/** The cell has letter i: can the others follow? */
function walk(at: number, i: number): boolean {
    if (i === last) return true;
    const letter = letters[i], next = letters[i + 1];
    grid[at] = 0;
    if (grid[at + 1] === next && walk(at + 1, i + 1)
        || grid[at - 1] === next && walk(at - 1, i + 1)
        || grid[at + 8] === next && walk(at + 8, i + 1)
        || grid[at - 8] === next && walk(at - 8, i + 1)) return true;
    grid[at] = letter;
    return false;
}
