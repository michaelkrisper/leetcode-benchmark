class MedianFinder {
    priority_queue<int> small;  // smaller half, at most one element more
    priority_queue<int, vector<int>, greater<int>> large;  // larger half

public:
    MedianFinder() {}

    void addNum(int num) {
        small.push(num);
        large.push(small.top());
        small.pop();
        if (large.size() > small.size()) {
            small.push(large.top());
            large.pop();
        }
    }

    double findMedian() {
        if (small.size() > large.size()) return small.top();
        return (small.top() + large.top()) / 2.0;
    }
};
