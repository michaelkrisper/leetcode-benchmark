// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out Solution.Words = $.toStrings()
class Solution {
    /** Four characters each, the first len count. */
    record Words(int[] words, int len) {
        List<String> toStrings() {
            var out = new ArrayList<String>();
            for (int w : words) out.add(new String(new char[] {(char) (w & 255), (char) (w >> 8 & 255), (char) (w >> 16 & 255), (char) (w >> 24)}, 0, len));
            return out;
        }
    }

    private static final String[] KEYS = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    public Words letterCombinations(String digits) {
        int n = digits.length();
        if (n == 0) return new Words(new int[0], 0);
        int[] words = {0};
        for (int i = 0; i < n; i++) words = append(words, KEYS[digits.charAt(i) - '2'], 8 * i);
        return new Words(words, n);
    }

    private static int[] append(int[] words, String letters, int shift) {
        int n = letters.length();
        int[] out = new int[words.length * n];
        int at = 0;
        for (int w : words) {
            for (int k = 0; k < n; k++) out[at++] = w | letters.charAt(k) << shift;
        }
        return out;
    }
}
