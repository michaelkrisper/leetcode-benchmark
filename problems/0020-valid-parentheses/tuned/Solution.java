// @algo Branch-free stack of bytes: every bracket is written, only the stack height depends on it, so there are no mispredicted jumps
// @in s byte[] = $.getBytes()
class Solution {
    private static final int START = 1 << 14;
    private static final byte[] KINDS = new byte[2 * START]; // of the open brackets; starts in the middle, bad input can also go down

    public boolean isValid(byte[] s) {
        byte[] kinds = KINDS;
        int top = START, bad = 0;
        kinds[top - 1] = 0;
        for (byte c : s) {
            int kind = c >> 4, closing = c + 1 >> 1 & 1; // same kind for both brackets of a pair
            kinds[top] = (byte) kind;
            bad |= -closing & (kinds[top - 1] ^ kind);
            top += 1 - 2 * closing;
        }
        return bad == 0 && top == START;
    }
}
