// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
public class Solution
{
    const int Start = 1 << 14;
    static readonly byte[] kinds = new byte[2 * Start]; // of the open brackets; starts in the middle, bad input can also go down

    public bool IsValid(string s)
    {
        var kinds = Solution.kinds;
        int top = Start, bad = 0;
        kinds[top - 1] = 0;
        foreach (char c in s)
        {
            int kind = c >> 4, closing = c + 1 >> 1 & 1; // same kind for both brackets of a pair
            kinds[top] = (byte)kind;
            bad |= -closing & (kinds[top - 1] ^ kind);
            top += 1 - 2 * closing;
        }
        return bad == 0 && top == Start;
    }
}
