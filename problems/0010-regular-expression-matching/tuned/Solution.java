// @algo Bit-parallel automaton instead of a table: bit j means that the first j parts of the pattern match; a letter costs a handful of bit instructions
class Solution {
    private static final int[] LETTERS = new int[26];

    public boolean isMatch(String s, String p) {
        int[] letters = LETTERS;
        Arrays.fill(letters, 0);
        int any = 0, star = 0, bit = 1; // bit j: part j of the pattern (a letter with its star)
        for (int i = 0; i < p.length(); i++) {
            char c = p.charAt(i);
            if (c == '*') {
                star |= bit >> 1;
                continue;
            }
            if (c == '.') any |= bit;
            else letters[c - 'a'] |= bit;
            bit <<= 1;
        }
        // Starred parts can be skipped: adding star carries a set bit through all following starred parts.
        int state = 1 | (((1 & star) + star) ^ star);
        for (int i = 0; i < s.length(); i++) {
            int hit = state & (letters[s.charAt(i) - 'a'] | any);
            state = (hit & star) | (hit & ~star) << 1;
            state |= ((state & star) + star) ^ star;
        }
        return (state & bit) != 0;
    }
}
