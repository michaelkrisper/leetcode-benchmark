// @algo All edges of the tree in one flat hash table (8 bytes per node) instead of 26 pointers per node: far less memory and fewer cache misses
public class Trie
{
    struct Edge
    {
        public uint Key; // parent node * 32 + letter, 0 = free
        public uint Child; // node * 2 + (a word ends here)
    }

    Edge[] edges = new Edge[1024];
    int bits = 10; // 2^bits slots
    uint nodes = 1;

    ref Edge SlotOf(uint key)
    {
        var edges = this.edges;
        uint i = key * 0x9E3779B1 >> 32 - bits;
        while (edges[i].Key != 0 && edges[i].Key != key) i = i + 1 & (uint)edges.Length - 1;
        return ref edges[i];
    }

    void Grow()
    {
        var old = edges;
        bits += 2;
        edges = new Edge[1 << bits];
        foreach (var e in old)
        {
            if (e.Key != 0) SlotOf(e.Key) = e;
        }
    }

    public void Insert(string word)
    {
        uint child = 0;
        ref Edge edge = ref edges[0];
        foreach (char c in word)
        {
            if (nodes * 2 > edges.Length) Grow();
            uint key = child / 2 * 32 + c - 'a' + 1;
            edge = ref SlotOf(key);
            if (edge.Key == 0) edge = new Edge { Key = key, Child = nodes++ * 2 };
            child = edge.Child;
        }
        edge.Child |= 1;
    }

    public bool Search(string word) => (Find(word) & 1) == 1;

    public bool StartsWith(string prefix) => Find(prefix) != 0;

    /// <summary>The node and whether a word ends there, 0 = not found.</summary>
    uint Find(string prefix)
    {
        uint child = 0;
        foreach (char c in prefix)
        {
            child = SlotOf(child / 2 * 32 + c - 'a' + 1).Child;
            if (child == 0) break;
        }
        return child;
    }
}
