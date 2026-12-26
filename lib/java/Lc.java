// Harness protocol: see lib/python/lc.py.
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.function.*;

class ListNode {
    int val;
    ListNode next;
    ListNode() {}
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}

class TreeNode {
    int val;
    TreeNode left;
    TreeNode right;
    TreeNode() {}
    TreeNode(int val) { this.val = val; }
    TreeNode(int val, TreeNode left, TreeNode right) {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}

class Lc {
    static final int MAX_NODES = 10_000_000;

    // ---- input: reads straight into the target type, so that little garbage is left for the timed part ----

    static final class In {
        final String s;
        int i;
        In(String s) { this.s = s; }
    }

    static <T> T load(String s, Function<In, T> read) { return read.apply(new In(s)); }

    static char peek(In p) {
        while (p.s.charAt(p.i) <= ' ') p.i++;
        return p.s.charAt(p.i);
    }

    // enters an array; false if it is empty (and then already left again)
    static boolean open(In p) {
        if (peek(p) != '[') throw new IllegalArgumentException("array expected at " + p.i + " in " + p.s);
        p.i++;
        if (peek(p) != ']') return true;
        p.i++;
        return false;
    }

    // after an element: true if another one follows
    static boolean more(In p) {
        char c = peek(p);
        p.i++;
        return c == ',';
    }

    // moves to the next scalar, whatever the nesting
    static void skip(In p) {
        for (char c = peek(p); c == '[' || c == ']' || c == ','; c = peek(p)) p.i++;
    }

    static String token(In p) {
        peek(p);
        int start = p.i;
        while (p.i < p.s.length() && ",] ".indexOf(p.s.charAt(p.i)) < 0) p.i++;
        return p.s.substring(start, p.i);
    }

    static long readLong(In p) {
        boolean neg = peek(p) == '-';
        if (neg) p.i++;
        int start = p.i;
        long x = 0;
        for (; p.i < p.s.length(); p.i++) {
            int d = p.s.charAt(p.i) - '0';
            if (d < 0 || d > 9) break;
            x = 10 * x + d;
        }
        if (p.i == start) throw new IllegalArgumentException("number expected at " + p.i + " in " + p.s);
        return neg ? -x : x;
    }

    static int readInt(In p) { return Math.toIntExact(readLong(p)); }
    static double readDouble(In p) { return Double.parseDouble(token(p)); }
    static boolean readBoolean(In p) { return Boolean.parseBoolean(token(p)); }
    static char readChar(In p) { return readString(p).charAt(0); }

    static String readString(In p) {
        if (peek(p) != '"') throw new IllegalArgumentException("string expected at " + p.i + " in " + p.s);
        int start = ++p.i;
        while (p.s.charAt(p.i) != '"' && p.s.charAt(p.i) != '\\') p.i++;
        if (p.s.charAt(p.i) == '"') return p.s.substring(start, p.i++);
        var sb = new StringBuilder(p.s.substring(start, p.i));
        for (char c; (c = p.s.charAt(p.i++)) != '"'; ) {
            if (c != '\\') {
                sb.append(c);
                continue;
            }
            switch (c = p.s.charAt(p.i++)) {
                case 'b' -> sb.append('\b');
                case 'f' -> sb.append('\f');
                case 'n' -> sb.append('\n');
                case 'r' -> sb.append('\r');
                case 't' -> sb.append('\t');
                case 'u' -> sb.append((char) Integer.parseInt(p.s.substring(p.i, p.i += 4), 16));
                default -> sb.append(c);
            }
        }
        return sb.toString();
    }

    // elements of an array of scalars; commas inside of strings only make it too large
    static int count(In p) {
        int n = 1;
        for (int i = p.i; p.s.charAt(i) != ']'; i++) if (p.s.charAt(i) == ',') n++;
        return n;
    }

    static int[] readInts(In p) {
        if (!open(p)) return new int[0];
        var a = new int[count(p)];
        int n = 0;
        do a[n++] = readInt(p); while (more(p));
        return a;
    }

    static long[] readLongs(In p) {
        if (!open(p)) return new long[0];
        var a = new long[count(p)];
        int n = 0;
        do a[n++] = readLong(p); while (more(p));
        return a;
    }

    static double[] readDoubles(In p) {
        if (!open(p)) return new double[0];
        var a = new double[count(p)];
        int n = 0;
        do a[n++] = readDouble(p); while (more(p));
        return a;
    }

    static boolean[] readBooleans(In p) {
        if (!open(p)) return new boolean[0];
        var a = new boolean[count(p)];
        int n = 0;
        do a[n++] = readBoolean(p); while (more(p));
        return a;
    }

    static char[] readChars(In p) {
        var sb = new StringBuilder();
        if (open(p)) do sb.append(readChar(p)); while (more(p));
        return sb.toString().toCharArray();
    }

    static <T> List<T> readList(In p, Function<In, T> read) {
        var a = new ArrayList<T>();
        if (open(p)) do a.add(read.apply(p)); while (more(p));
        return a;
    }

    static <T> T[] readArray(In p, IntFunction<T[]> make, Function<In, ? extends T> read) {
        var a = new ArrayList<T>();
        if (open(p)) do a.add(read.apply(p)); while (more(p));
        return a.toArray(make);
    }

    static ListNode readListNode(In p) {
        var head = new ListNode();
        var tail = head;
        if (open(p)) do tail = tail.next = new ListNode(readInt(p)); while (more(p));
        return head.next;
    }

    static TreeNode readTreeNode(In p) {
        if (!open(p)) return null;
        var queue = new ArrayDeque<TreeNode>();
        TreeNode root = null, node = null;
        boolean left = false;
        do {
            var child = peek(p) == 'n' ? null : new TreeNode(readInt(p));
            if (child == null) p.i += 4;
            else queue.add(child);
            if (root == null) {
                root = child;
            } else if (left) {
                node.left = child;
            } else {
                node.right = child;
            }
            left = !left;
            if (left) node = queue.poll();
        } while (more(p));
        return root;
    }

    // ---- node types about identity ----

    static ListNode nodeAt(ListNode p, int k) {
        if (k < 0) return null;
        while (k-- > 0) p = p.next;
        return p;
    }

    static ListNode linkTail(ListNode head, ListNode target) {
        if (head == null) return target;
        var tail = head;
        while (tail.next != null) tail = tail.next;
        tail.next = target;
        return head;
    }

    // [values, k] with the tail linked to node k of other, or of the list itself
    static ListNode loadLinked(String s, ListNode other, boolean cycle) {
        var p = new In(s);
        open(p);
        var head = readListNode(p);
        more(p);
        return linkTail(head, nodeAt(cycle ? head : other, readInt(p)));
    }

    static ListNode loadCycle(String s) { return loadLinked(s, null, true); }
    static ListNode loadJoin(String s, ListNode other) { return loadLinked(s, other, false); }

    // index of node in the list, -1 for null, -2 for a node that is not part of it
    static String listIndex(Object node, Object head) {
        if (node == null) return "-1";
        var seen = Collections.newSetFromMap(new IdentityHashMap<ListNode, Boolean>());
        int i = 0;
        for (var p = (ListNode) head; p != null && seen.add(p); p = p.next, i++) {
            if (p == node) return String.valueOf(i);
        }
        return "-2";
    }

    /** Tree as an array for tuned solutions: nodes in preorder, children by index, 1 = root, 0 = no node. Returns val, left and right. */
    static int[][] flat(TreeNode root) {
        var nodes = new ArrayList<TreeNode>();
        nodes.add(null);
        var stack = new ArrayDeque<TreeNode>();
        if (root != null) stack.push(root);
        var index = new IdentityHashMap<TreeNode, Integer>();
        while (!stack.isEmpty()) {
            var node = stack.pop();
            index.put(node, nodes.size());
            nodes.add(node);
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        var out = new int[3][nodes.size()];
        for (int i = 1; i < nodes.size(); i++) {
            var node = nodes.get(i);
            out[0][i] = node.val;
            if (node.left != null) out[1][i] = index.get(node.left);
            if (node.right != null) out[2][i] = index.get(node.right);
        }
        return out;
    }

    static TreeNode tree(int[][] t) {
        var nodes = new TreeNode[t[0].length];
        for (int i = 1; i < nodes.length; i++) nodes[i] = new TreeNode(t[0][i]);
        for (int i = 1; i < nodes.length; i++) {
            nodes[i].left = nodes[t[1][i]];
            nodes[i].right = nodes[t[2][i]];
        }
        return nodes.length > 1 ? nodes[1] : null;
    }

    /** List as an array for tuned solutions. */
    static int[] values(ListNode head) {
        var out = java.util.stream.IntStream.builder();
        for (; head != null; head = head.next) out.add(head.val);
        return out.build().toArray();
    }

    static ListNode list(int[] vals) {
        ListNode head = null;
        for (int i = vals.length - 1; i >= 0; i--) head = new ListNode(vals[i], head);
        return head;
    }

    static TreeNode searchTree(TreeNode root, Predicate<TreeNode> found) {
        var stack = new ArrayDeque<TreeNode>();
        if (root != null) stack.push(root);
        while (!stack.isEmpty()) {
            var node = stack.pop();
            if (found.test(node)) return node;
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        return null;
    }

    static TreeNode findNode(String s, TreeNode root) {
        int val = Integer.parseInt(s.trim());
        return searchTree(root, x -> x.val == val);
    }

    static String treeVal(Object node, Object root) {
        if (node == null) return "null";
        return searchTree((TreeNode) root, x -> x == node) == null
            ? "\"not a node of the input tree\"" : String.valueOf(((TreeNode) node).val);
    }

    // ---- output ----

    static String dump(Object o) {
        var sb = new StringBuilder();
        write(sb, o);
        return sb.toString();
    }

    static void write(StringBuilder sb, Object o) {
        switch (o) {
            case null -> sb.append("[]"); // null ListNode/TreeNode
            case String s -> quote(sb, s);
            case Character c -> quote(sb, c.toString());
            case int[] a -> join(sb, a.length, i -> sb.append(a[i]));
            case long[] a -> join(sb, a.length, i -> sb.append(a[i]));
            case double[] a -> join(sb, a.length, i -> sb.append(a[i]));
            case boolean[] a -> join(sb, a.length, i -> sb.append(a[i]));
            case char[] a -> join(sb, a.length, i -> quote(sb, String.valueOf(a[i])));
            case Object[] a -> join(sb, a.length, i -> write(sb, a[i]));
            case List<?> a -> {
                char sep = '[';
                for (var x : a) {
                    sb.append(sep);
                    write(sb, x);
                    sep = ',';
                }
                sb.append(a.isEmpty() ? "[]" : "]");
            }
            case ListNode head -> {
                int n = 0;
                for (var p = head; p != null; p = p.next) {
                    if (n >= MAX_NODES) throw new IllegalStateException("list too long (cycle?)");
                    sb.append(n++ == 0 ? '[' : ',').append(p.val);
                }
                sb.append(']');
            }
            case TreeNode root -> {
                var nodes = new ArrayList<TreeNode>();
                nodes.add(root);
                for (int i = 0; i < nodes.size(); i++) {
                    if (i >= 2 * MAX_NODES) throw new IllegalStateException("tree too large (cycle?)");
                    var node = nodes.get(i);
                    if (node == null) continue;
                    nodes.add(node.left);
                    nodes.add(node.right);
                }
                while (nodes.getLast() == null) nodes.removeLast();
                join(sb, nodes.size(), i -> {
                    if (nodes.get(i) == null) sb.append("null");
                    else sb.append(nodes.get(i).val);
                });
            }
            default -> sb.append(o);
        }
    }

    static void join(StringBuilder sb, int n, IntConsumer element) {
        sb.append('[');
        for (int i = 0; i < n; i++) {
            if (i > 0) sb.append(',');
            element.accept(i);
        }
        sb.append(']');
    }

    static void quote(StringBuilder sb, String s) {
        sb.append('"');
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '"' || c == '\\') sb.append('\\').append(c);
            else if (c < ' ' || Character.isSurrogate(c)) sb.append(String.format("\\u%04x", (int) c));
            else sb.append(c);
        }
        sb.append('"');
    }

    // ---- run ----

    // long enough for the JIT, first half ignored
    static long timerOverhead() {
        var samples = new long[20001];
        for (int i = 0; i < samples.length; i++) {
            long t0 = System.nanoTime();
            samples[i] = System.nanoTime() - t0;
        }
        var warm = Arrays.copyOfRange(samples, 10000, samples.length);
        Arrays.sort(warm);
        return warm[5000];
    }

    static <A, R> void run(int nargs, Function<String[], A> parse, Function<A, R> solve, Function<R, String> fmt) {
        System.err.println("timer_ns " + timerOverhead());
        try (var in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8), 1 << 16);
             var out = new BufferedWriter(new OutputStreamWriter(System.out, StandardCharsets.UTF_8), 1 << 16)) {
            int reps = Integer.parseInt(in.readLine().trim());
            int n = Integer.parseInt(in.readLine().trim());
            var times = new long[reps];
            var lines = new String[nargs];
            for (int c = 0; c < n; c++) {
                for (int i = 0; i < nargs; i++) lines[i] = in.readLine();
                R res = null;
                for (int r = 0; r < reps; r++) {
                    A a = parse.apply(lines);
                    long t0 = System.nanoTime();
                    res = solve.apply(a);
                    times[r] += System.nanoTime() - t0;
                }
                out.write(fmt.apply(res));
                out.write('\n');
            }
            out.flush();
            var sb = new StringBuilder("solve_ns");
            for (long t : times) sb.append(' ').append(t);
            System.err.println(sb);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
