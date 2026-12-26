public class MinStack
{
    private readonly Stack<int> vals = new();
    private readonly Stack<int> mins = new();  // minimum of all values up to the same height

    public MinStack()
    {
    }

    public void Push(int val)
    {
        vals.Push(val);
        mins.Push(mins.Count == 0 ? val : Math.Min(val, mins.Peek()));
    }

    public void Pop()
    {
        vals.Pop();
        mins.Pop();
    }

    public int Top()
    {
        return vals.Peek();
    }

    public int GetMin()
    {
        return mins.Peek();
    }
}
