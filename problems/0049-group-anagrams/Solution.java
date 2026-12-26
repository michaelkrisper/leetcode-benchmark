class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        var groups = new HashMap<String, List<String>>();
        for (String s : strs) {
            char[] letters = s.toCharArray();
            Arrays.sort(letters);
            groups.computeIfAbsent(new String(letters), key -> new ArrayList<>()).add(s);
        }
        return new ArrayList<>(groups.values());
    }
}
