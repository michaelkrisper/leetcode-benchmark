class Solution {
    public int longestValidParentheses(String s) {
        int best = 0;
        var stack = new int[s.length() + 1]; // indices of unmatched '(' on top of the last unmatched ')'
        int top = 0;
        stack[0] = -1;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') {
                stack[++top] = i;
            } else if (top == 0) {
                stack[0] = i;
            } else {
                best = Math.max(best, i - stack[--top]);
            }
        }
        return best;
    }
}
