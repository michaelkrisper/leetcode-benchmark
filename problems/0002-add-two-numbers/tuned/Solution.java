// @algo Digits as bytes: one 64-bit addition adds 8 digits, adding 246 per byte makes the carry ripple by itself; one memory block instead of a node per digit
// @in l1 Solution.Digits = Solution.Digits.of($)
// @in l2 Solution.Digits = Solution.Digits.of($)
// @out Solution.Digits = $.toList()
class Solution {
    private static final long EACH = 0x0101010101010101L;

    /** 8 digits per word, one per byte, lowest first, then zeros. */
    record Digits(long[] words, int size) {
        static Digits of(ListNode head) {
            int[] vals = Lc.values(head);
            long[] words = new long[13];
            for (int i = 0; i < vals.length; i++) words[i / 8] |= (long) vals[i] << i % 8 * 8;
            return new Digits(words, vals.length);
        }

        ListNode toList() {
            int[] vals = new int[size];
            for (int i = 0; i < size; i++) vals[i] = (int) (words[i / 8] >> i % 8 * 8) & 255;
            return Lc.list(vals);
        }
    }

    public Digits addTwoNumbers(Digits l1, Digits l2) {
        long[] a = l1.words, b = l2.words, sum = new long[13];
        long carry = 0;
        for (int i = 0; i < sum.length; i++) {
            long s = a[i] + b[i] + carry + 246 * EACH; // a byte overflows if its sum is at least 10
            carry = s >= 0 || Long.compareUnsigned(s, 246 * EACH) < 0 ? 1 : 0;
            sum[i] = s - (s >>> 7 & EACH) * 246; // the others are 246 too large
        }
        int size = Math.max(l1.size, l2.size);
        return new Digits(sum, size + ((int) (sum[size / 8] >> size % 8 * 8) & 1));
    }
}
