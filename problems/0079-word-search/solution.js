/**
 * @param {character[][]} board
 * @param {string} word
 * @return {boolean}
 */
var exist = function (board, word) {
    const m = board.length, n = board[0].length;
    const search = (r, c, k) => {
        if (r < 0 || r >= m || c < 0 || c >= n || board[r][c] !== word[k]) return false;
        if (k === word.length - 1) return true;
        board[r][c] = "#"; // visited
        const found = search(r, c + 1, k + 1) || search(r, c - 1, k + 1)
            || search(r + 1, c, k + 1) || search(r - 1, c, k + 1);
        board[r][c] = word[k];
        return found;
    };
    for (let r = 0; r < m; r++) {
        for (let c = 0; c < n; c++) {
            if (search(r, c, 0)) return true;
        }
    }
    return false;
};
