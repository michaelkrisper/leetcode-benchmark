// @algo Bit-parallel: one machine word computes 64 cells of a row at once with one addition including the carry
class Solution {
    public int longestCommonSubsequence(String text1, String text2) {
        int words = (text1.length() + 63) / 64;
        long[][] match = new long[26][words]; // positions of each letter in text1
        for (int i = 0; i < text1.length(); i++) match[text1.charAt(i) - 'a'][i / 64] |= 1L << i; // shifts use the low 6 bits
        long[] row = new long[words]; // bit i is 0 if the result grows with letter i of text1
        Arrays.fill(row, -1);
        for (int j = 0; j < text2.length(); j++) step(row, match[text2.charAt(j) - 'a']);
        int res = 0;
        for (long v : row) res += Long.bitCount(~v);
        return res;
    }

    private static void step(long[] row, long[] eq) {
        long carry = 0;
        for (int w = 0; w < row.length; w++) {
            long v = row[w], add = v & eq[w], sum = v + add + carry;
            carry = (v & add | (v | add) & ~sum) >>> 63;
            row[w] = sum | (v & ~eq[w]);
        }
    }
}
