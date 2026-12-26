// @algo Same as the normal solution: merging the letters with bit masks was slower with the JIT
class Solution {
    public List<Integer> partitionLabels(String s) {
        var last = new int[26];
        for (int i = 0; i < s.length(); i++) last[s.charAt(i) - 'a'] = i;
        var res = new ArrayList<Integer>();
        int start = 0, end = 0;
        for (int i = 0; i < s.length(); i++) {
            end = Math.max(end, last[s.charAt(i) - 'a']);
            if (i == end) {
                res.add(end - start + 1);
                start = i + 1;
            }
        }
        return res;
    }
}
