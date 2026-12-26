// @algo Entries addressed directly by the key (at most 10001) instead of a hash map; the order is a ring of indices in the same array
public class LRUCache
{
    const int Head = 10001; // after the largest key

    struct Entry
    {
        public int Value; // -1: not in the cache
        public short Prev, Next;
    }

    readonly Entry[] at = new Entry[Head + 1]; // ring through Head: its next is the most, its prev the least recently used key
    int unused;

    public LRUCache(int capacity)
    {
        unused = capacity;
        Array.Fill(at, new Entry { Value = -1, Prev = Head, Next = Head });
    }

    public int Get(int key)
    {
        ref var e = ref at[key];
        if (e.Value >= 0)
        {
            Unlink(ref e);
            PushFront(ref e, key);
        }
        return e.Value;
    }

    public void Put(int key, int value)
    {
        ref var e = ref at[key];
        if (e.Value >= 0)
        {
            Unlink(ref e);
        }
        else if (unused > 0)
        {
            unused--;
        }
        else
        {
            ref var last = ref at[at[Head].Prev];
            last.Value = -1;
            Unlink(ref last);
        }
        e.Value = value;
        PushFront(ref e, key);
    }

    void Unlink(ref Entry e)
    {
        at[e.Prev].Next = e.Next;
        at[e.Next].Prev = e.Prev;
    }

    void PushFront(ref Entry e, int key)
    {
        ref var head = ref at[Head];
        e.Prev = Head;
        e.Next = head.Next;
        at[head.Next].Prev = (short)key;
        head.Next = (short)key;
    }
}
