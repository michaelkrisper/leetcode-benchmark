class Trie {
    private final Trie[] children = new Trie[26];
    private boolean isWord;

    public Trie() {
    }

    public void insert(String word) {
        var node = this;
        for (int i = 0; i < word.length(); i++) {
            int c = word.charAt(i) - 'a';
            if (node.children[c] == null) node.children[c] = new Trie();
            node = node.children[c];
        }
        node.isWord = true;
    }

    public boolean search(String word) {
        var node = find(word);
        return node != null && node.isWord;
    }

    public boolean startsWith(String prefix) {
        return find(prefix) != null;
    }

    private Trie find(String prefix) {
        var node = this;
        for (int i = 0; i < prefix.length() && node != null; i++) node = node.children[prefix.charAt(i) - 'a'];
        return node;
    }
}
