class Solution {
    private record Group(int start, int times) {}

    public String decodeString(String s) {
        var out = new StringBuilder();
        var open = new ArrayDeque<Group>();
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isDigit(c)) {
                count = 10 * count + (c - '0');
            } else if (c == '[') {
                open.push(new Group(out.length(), count));
                count = 0;
            } else if (c == ']') {
                var group = open.pop();
                out.repeat(out.substring(group.start), group.times - 1);
            } else {
                out.append(c);
            }
        }
        return out.toString();
    }
}
