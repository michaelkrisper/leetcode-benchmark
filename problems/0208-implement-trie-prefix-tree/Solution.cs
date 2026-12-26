public class Trie
{
    private readonly Trie[] children = new Trie[26];
    private bool isWord;

    public Trie()
    {
    }

    public void Insert(string word)
    {
        var node = this;
        foreach (char c in word)
        {
            node = node.children[c - 'a'] ??= new Trie();
        }
        node.isWord = true;
    }

    public bool Search(string word)
    {
        var node = Find(word);
        return node != null && node.isWord;
    }

    public bool StartsWith(string prefix)
    {
        return Find(prefix) != null;
    }

    private Trie Find(string prefix)
    {
        var node = this;
        foreach (char c in prefix)
        {
            node = node.children[c - 'a'];
            if (node == null) return null;
        }
        return node;
    }
}
