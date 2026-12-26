class Solution {
    private static final String[] KEYS = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};

    public List<String> letterCombinations(String digits) {
        var res = new ArrayList<String>();
        if (!digits.isEmpty()) extend(digits, 0, new char[digits.length()], res);
        return res;
    }

    private static void extend(String digits, int pos, char[] prefix, List<String> res) {
        if (pos == digits.length()) {
            res.add(new String(prefix));
            return;
        }
        String letters = KEYS[digits.charAt(pos) - '0'];
        for (int i = 0; i < letters.length(); i++) {
            prefix[pos] = letters.charAt(i);
            extend(digits, pos + 1, prefix, res);
        }
    }
}
