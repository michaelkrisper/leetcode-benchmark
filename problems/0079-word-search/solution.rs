impl Solution {
    pub fn exist(mut board: Vec<Vec<char>>, word: String) -> bool {
        let word: Vec<char> = word.chars().collect();
        for r in 0..board.len() {
            for c in 0..board[0].len() {
                if Self::search(&mut board, r, c, &word) {
                    return true;
                }
            }
        }
        false
    }

    fn search(board: &mut Vec<Vec<char>>, r: usize, c: usize, word: &[char]) -> bool {
        // stepping left of or above the board wraps around and fails the bounds check
        if r >= board.len() || c >= board[0].len() || board[r][c] != word[0] {
            return false;
        }
        if word.len() == 1 {
            return true;
        }
        board[r][c] = '#'; // visited
        let rest = &word[1..];
        let found = Self::search(board, r, c + 1, rest)
            || Self::search(board, r, c.wrapping_sub(1), rest)
            || Self::search(board, r + 1, c, rest)
            || Self::search(board, r.wrapping_sub(1), c, rest);
        board[r][c] = word[0];
        found
    }
}
