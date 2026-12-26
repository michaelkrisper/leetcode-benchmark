// @algo Board as a bit mask in one register: neighbours, matching letters and unvisited cells with a few bit operations (no check of the letter frequencies in advance, it would defeat the benchmark)
public class Solution
{
    public bool Exist(char[][] board, string word)
    {
        Span<ulong> cells = stackalloc ulong[128], at = stackalloc ulong[word.Length]; // at: cells of each letter of the word, 8 bits per row
        cells.Clear();
        for (int r = 0; r < board.Length; r++)
        {
            for (int c = 0; c < board[r].Length; c++) cells[board[r][c]] |= 1UL << 8 * r + c;
        }
        for (int i = 0; i < word.Length; i++) at[i] = cells[word[i]];
        return Walk(at, 0, at[0], ~0UL);
    }

    /// <summary>next: cells where letter i can be.</summary>
    static bool Walk(ReadOnlySpan<ulong> at, int i, ulong next, ulong free)
    {
        if (++i == at.Length) return next != 0;
        for (; next != 0; next &= next - 1)
        {
            ulong cell = next & 0 - next, rest = free ^ cell;
            ulong near = (cell << 1 | cell >> 1 | cell << 8 | cell >> 8) & rest & at[i];
            if (near != 0 && Walk(at, i, near, rest)) return true;
        }
        return false;
    }
}
