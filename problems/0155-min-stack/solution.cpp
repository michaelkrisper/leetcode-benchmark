class MinStack {
    vector<int> vals;
    vector<int> mins;  // mins[i] = minimum of vals[0..i]

public:
    MinStack() {}

    void push(int val) {
        vals.push_back(val);
        mins.push_back(mins.empty() ? val : min(val, mins.back()));
    }

    void pop() {
        vals.pop_back();
        mins.pop_back();
    }

    int top() {
        return vals.back();
    }

    int getMin() {
        return mins.back();
    }
};
