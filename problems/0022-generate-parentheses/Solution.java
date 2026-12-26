class Solution {
    public List<String> generateParenthesis(int n) {
        var res = new ArrayList<String>();
        extend(n, 0, 0, new char[2 * n], res);
        return res;
    }

    private static void extend(int n, int opened, int closed, char[] prefix, List<String> res) {
        if (closed == n) {
            res.add(new String(prefix));
            return;
        }
        if (opened < n) {
            prefix[opened + closed] = '(';
            extend(n, opened + 1, closed, prefix, res);
        }
        if (closed < opened) {
            prefix[opened + closed] = ')';
            extend(n, opened, closed + 1, prefix, res);
        }
    }
}
