// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
public class Solution
{
    public bool IsMatch(string s, string p)
    {
        Span<uint> letters = stackalloc uint[26];
        uint any = 0, star = 0, bit = 1; // bit j: part j of the pattern (a letter with its star)
        foreach (char c in p)
        {
            if (c == '*')
            {
                star |= bit >> 1;
                continue;
            }
            if (c == '.') any |= bit;
            else letters[c - 'a'] |= bit;
            bit <<= 1;
        }
        // Starred parts can be skipped: adding star carries a set bit through all following starred parts.
        uint state = 1 | (((1 & star) + star) ^ star);
        foreach (char c in s)
        {
            uint hit = state & (letters[c - 'a'] | any);
            state = (hit & star) | (hit & ~star) << 1;
            state |= ((state & star) + star) ^ star;
        }
        return (state & bit) != 0;
    }
}
