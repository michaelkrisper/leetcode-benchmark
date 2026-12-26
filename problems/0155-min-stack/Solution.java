class MinStack {
    private final Deque<Integer> vals = new ArrayDeque<>();
    private final Deque<Integer> mins = new ArrayDeque<>(); // minimum of all values up to the same height

    public MinStack() {
    }

    public void push(int val) {
        vals.push(val);
        mins.push(mins.isEmpty() ? val : Math.min(val, mins.peek()));
    }

    public void pop() {
        vals.pop();
        mins.pop();
    }

    public int top() {
        return vals.peek();
    }

    public int getMin() {
        return mins.peek();
    }
}
