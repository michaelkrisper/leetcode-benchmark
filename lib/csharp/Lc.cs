// Harness protocol: see lib/python/lc.py.
using System.Collections;
using System.Diagnostics;
using System.Globalization;
using System.Text;
using System.Text.Json;

public class ListNode
{
    public int val;
    public ListNode next;
    public ListNode(int val = 0, ListNode next = null)
    {
        this.val = val;
        this.next = next;
    }
}

public class TreeNode
{
    public int val;
    public TreeNode left;
    public TreeNode right;
    public TreeNode(int val = 0, TreeNode left = null, TreeNode right = null)
    {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}

#if LC_RANDOM_LIST
public class Node
{
    public int val;
    public Node next;
    public Node random;
    public Node(int _val)
    {
        val = _val;
        next = null;
        random = null;
    }
}
#endif

public readonly record struct FlatNode(int Val, ushort Left, ushort Right);

public static class Lc
{
    const int MaxNodes = 10_000_000;

    public static T Load<T>(string s)
    {
        using var doc = JsonDocument.Parse(s);
        return (T)Conv(doc.RootElement, typeof(T));
    }

    static object Conv(JsonElement e, Type t)
    {
        if (t == typeof(int)) return e.GetInt32();
        if (t == typeof(long)) return e.GetInt64();
        if (t == typeof(double)) return e.GetDouble();
        if (t == typeof(bool)) return e.GetBoolean();
        if (t == typeof(string)) return e.GetString();
        if (t == typeof(char)) return e.GetString()[0];
        if (t == typeof(int[]))
        {
            var a = new int[e.GetArrayLength()];
            int i = 0;
            foreach (var x in e.EnumerateArray()) a[i++] = x.GetInt32();
            return a;
        }
        if (t == typeof(ListNode))
        {
            var vals = (int[])Conv(e, typeof(int[]));
            ListNode head = null;
            for (int i = vals.Length - 1; i >= 0; i--) head = new ListNode(vals[i], head);
            return head;
        }
        if (t == typeof(TreeNode)) return ToTree(e);
        if (t.IsArray)
        {
            var et = t.GetElementType();
            var arr = Array.CreateInstance(et, e.GetArrayLength());
            int i = 0;
            foreach (var x in e.EnumerateArray()) arr.SetValue(Conv(x, et), i++);
            return arr;
        }
        if (t.IsGenericType && t.GetGenericTypeDefinition() == typeof(IList<>))
        {
            var et = t.GetGenericArguments()[0];
            var list = (IList)Activator.CreateInstance(typeof(List<>).MakeGenericType(et));
            foreach (var x in e.EnumerateArray()) list.Add(Conv(x, et));
            return list;
        }
        throw new NotSupportedException("cannot load " + t);
    }

    static TreeNode ToTree(JsonElement e)
    {
        var v = e.EnumerateArray().ToArray();
        if (v.Length == 0 || v[0].ValueKind == JsonValueKind.Null) return null;
        var root = new TreeNode(v[0].GetInt32());
        var queue = new List<TreeNode> { root };
        for (int i = 1, qi = 0; i < v.Length; qi++)
        {
            var node = queue[qi];
            if (v[i].ValueKind != JsonValueKind.Null) queue.Add(node.left = new TreeNode(v[i].GetInt32()));
            i++;
            if (i < v.Length && v[i].ValueKind != JsonValueKind.Null) queue.Add(node.right = new TreeNode(v[i].GetInt32()));
            i++;
        }
        return root;
    }

    // ---- node types about identity ----

    static ListNode NodeAt(ListNode p, int k)
    {
        if (k < 0) return null;
        while (k-- > 0) p = p.next;
        return p;
    }

    static ListNode LinkTail(ListNode head, ListNode target)
    {
        if (head == null) return target;
        var tail = head;
        while (tail.next != null) tail = tail.next;
        tail.next = target;
        return head;
    }

    static (ListNode, int) ListAndIndex(string s)
    {
        using var doc = JsonDocument.Parse(s);
        return ((ListNode)Conv(doc.RootElement[0], typeof(ListNode)), doc.RootElement[1].GetInt32());
    }

    public static ListNode LoadCycle(string s)
    {
        var (head, pos) = ListAndIndex(s);
        return LinkTail(head, NodeAt(head, pos));
    }

    public static ListNode LoadJoin(string s, ListNode other)
    {
        var (head, k) = ListAndIndex(s);
        return LinkTail(head, NodeAt(other, k));
    }

    // index of node in the list, -1 for null, -2 for a node that is not part of it
    public static string ListIndex(ListNode node, ListNode head)
    {
        if (node == null) return "-1";
        var seen = new HashSet<ListNode>();
        for (int i = 0; head != null && seen.Add(head); head = head.next, i++)
        {
            if (head == node) return i.ToString();
        }
        return "-2";
    }

    /// <summary>Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node.</summary>
    public static FlatNode[] Flat(TreeNode root)
    {
        var stack = new Stack<(TreeNode Node, int Parent, bool Right)>();
        var nodes = new List<FlatNode> { default };
        stack.Push((root, 0, false));
        while (stack.TryPop(out var e))
        {
            if (e.Node == null) continue;
            ushort n = (ushort)nodes.Count;
            nodes.Add(new(e.Node.val, 0, 0));
            if (e.Right) nodes[e.Parent] = nodes[e.Parent] with { Right = n };
            else if (e.Parent > 0) nodes[e.Parent] = nodes[e.Parent] with { Left = n };
            stack.Push((e.Node.right, n, true));
            stack.Push((e.Node.left, n, false));
        }
        return nodes.ToArray();
    }

    public static TreeNode Tree(FlatNode[] t)
    {
        var nodes = t.Select((x, i) => i == 0 ? null : new TreeNode(x.Val)).ToArray();
        for (int i = 1; i < t.Length; i++) (nodes[i].left, nodes[i].right) = (nodes[t[i].Left], nodes[t[i].Right]);
        return nodes.ElementAtOrDefault(1);
    }

    /// <summary>List as an array for tuned solutions.</summary>
    public static int[] Values(ListNode head)
    {
        var vals = new List<int>();
        for (; head != null; head = head.next) vals.Add(head.val);
        return vals.ToArray();
    }

    public static ListNode List(int[] vals)
    {
        ListNode head = null;
        for (int i = vals.Length - 1; i >= 0; i--) head = new ListNode(vals[i], head);
        return head;
    }

    static TreeNode SearchTree(TreeNode root, Func<TreeNode, bool> found)
    {
        var stack = new Stack<TreeNode>();
        stack.Push(root);
        while (stack.TryPop(out var node))
        {
            if (node == null) continue;
            if (found(node)) return node;
            stack.Push(node.right);
            stack.Push(node.left);
        }
        return null;
    }

    public static TreeNode FindNode(string s, TreeNode root)
    {
        int val = int.Parse(s, CultureInfo.InvariantCulture);
        return SearchTree(root, x => x.val == val);
    }

    public static string TreeVal(TreeNode node, TreeNode root)
    {
        if (node == null) return "null";
        return SearchTree(root, x => x == node) == null ? "\"not a node of the input tree\"" : node.val.ToString();
    }

#if LC_RANDOM_LIST
    public static Node LoadRandom(string s)
    {
        using var doc = JsonDocument.Parse(s);
        var items = doc.RootElement.EnumerateArray().ToArray();
        var nodes = items.Select(x => new Node(x[0].GetInt32())).ToArray();
        for (int i = 0; i < nodes.Length; i++)
        {
            if (i + 1 < nodes.Length) nodes[i].next = nodes[i + 1];
            if (items[i][1].ValueKind != JsonValueKind.Null) nodes[i].random = nodes[items[i][1].GetInt32()];
        }
        return nodes.Length == 0 ? null : nodes[0];
    }

    // distinct nodes along next -> index, stops at a cycle
    static (List<Node>, Dictionary<Node, int>) Walk(Node p)
    {
        var nodes = new List<Node>();
        var index = new Dictionary<Node, int>();
        for (; p != null && index.TryAdd(p, nodes.Count); p = p.next) nodes.Add(p);
        return (nodes, index);
    }

    static string DumpRandom((List<Node> nodes, Dictionary<Node, int> index) w) => "[" + string.Join(",", w.nodes.Select(x =>
        $"[{x.val},{(x.random == null ? "null" : w.index.GetValueOrDefault(x.random, -1).ToString())}]")) + "]";

    // encoded copy, or a message if it shares nodes with the original or the original was changed
    public static string DumpCopy(Node copy, Node orig)
    {
        var old = Walk(orig);
        var dup = Walk(copy);
        if (dup.Item1.Any(x => old.Item2.ContainsKey(x) || (x.random != null && old.Item2.ContainsKey(x.random))))
            return "\"not a deep copy\"";
        var res = DumpRandom(dup);
        return res == DumpRandom(old) ? res : "\"copy and original differ after the call\"";
    }
#endif

    public static string Dump(object o)
    {
        var sb = new StringBuilder();
        Write(sb, o);
        return sb.ToString();
    }

    static void Write(StringBuilder sb, object o)
    {
        switch (o)
        {
            case null: sb.Append("[]"); break;  // null ListNode/TreeNode
            case string s: sb.Append(JsonSerializer.Serialize(s)); break;
            case char c: sb.Append(JsonSerializer.Serialize(c.ToString())); break;
            case bool b: sb.Append(b ? "true" : "false"); break;
            case double d: sb.Append(d.ToString("R", CultureInfo.InvariantCulture)); break;
            case ListNode l:
                sb.Append('[');
                for (int n = 0; l != null; l = l.next, n++)
                {
                    if (n >= MaxNodes) throw new InvalidOperationException("list too long (cycle?)");
                    if (n > 0) sb.Append(',');
                    sb.Append(l.val.ToString(CultureInfo.InvariantCulture));
                }
                sb.Append(']');
                break;
            case TreeNode t:
                var vals = new List<int?>();
                var queue = new List<TreeNode> { t };
                for (int qi = 0; qi < queue.Count; qi++)
                {
                    var node = queue[qi];
                    if (node == null) { vals.Add(null); continue; }
                    if (vals.Count >= MaxNodes) throw new InvalidOperationException("tree too large (cycle?)");
                    vals.Add(node.val);
                    queue.Add(node.left);
                    queue.Add(node.right);
                }
                while (vals.Count > 0 && vals[^1] == null) vals.RemoveAt(vals.Count - 1);
                sb.Append('[').AppendJoin(",", vals.Select(v => v?.ToString(CultureInfo.InvariantCulture) ?? "null")).Append(']');
                break;
            case IEnumerable en:
                sb.Append('[');
                bool first = true;
                foreach (var x in en)
                {
                    if (!first) sb.Append(',');
                    first = false;
                    Write(sb, x);
                }
                sb.Append(']');
                break;
            default: sb.Append(Convert.ToString(o, CultureInfo.InvariantCulture)); break;
        }
    }

    static long TimerOverhead(double nsPerTick)
    {
        var samples = new long[2001];
        for (int i = 0; i < samples.Length; i++)
        {
            long t0 = Stopwatch.GetTimestamp();
            samples[i] = (long)((Stopwatch.GetTimestamp() - t0) * nsPerTick);
        }
        Array.Sort(samples);
        return samples[1000];
    }

    public static void Run<A, R>(int nargs, Func<string[], A> parse, Func<A, R> solve, Func<R, string> fmt)
    {
        Console.Error.WriteLine("timer_ns " + TimerOverhead(1e9 / Stopwatch.Frequency));
        using var input = new StreamReader(Console.OpenStandardInput(), bufferSize: 1 << 16);
        using var output = new StreamWriter(Console.OpenStandardOutput(), bufferSize: 1 << 16);
        int reps = int.Parse(input.ReadLine());
        int n = int.Parse(input.ReadLine());
        var times = new long[reps];
        var lines = new string[nargs];
        double nsPerTick = 1e9 / Stopwatch.Frequency;
        for (int c = 0; c < n; c++)
        {
            for (int i = 0; i < nargs; i++) lines[i] = input.ReadLine();
            R res = default;
            for (int r = 0; r < reps; r++)
            {
                A a = parse(lines);
                long t0 = Stopwatch.GetTimestamp();
                res = solve(a);
                times[r] += (long)((Stopwatch.GetTimestamp() - t0) * nsPerTick);
            }
            output.WriteLine(fmt(res));
        }
        output.Flush();
        Console.Error.WriteLine("solve_ns " + string.Join(" ", times));
    }
}
