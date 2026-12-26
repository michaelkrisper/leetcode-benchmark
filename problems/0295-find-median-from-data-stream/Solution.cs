public class MedianFinder
{
    private readonly PriorityQueue<int, int> small = new();  // smaller half (negated priority), at most one element more
    private readonly PriorityQueue<int, int> large = new();  // larger half

    public MedianFinder()
    {
    }

    public void AddNum(int num)
    {
        small.Enqueue(num, -num);
        int x = small.Dequeue();
        large.Enqueue(x, x);
        if (large.Count > small.Count)
        {
            x = large.Dequeue();
            small.Enqueue(x, -x);
        }
    }

    public double FindMedian()
    {
        if (small.Count > large.Count) return small.Peek();
        return (small.Peek() + large.Peek()) / 2.0;
    }
}
