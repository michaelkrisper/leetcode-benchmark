class Solution {
public:
    int climbStairs(int n) {
        int prev = 0, cur = 1;
        while (n-- > 0) {
            int next = prev + cur;
            prev = cur;
            cur = next;
        }
        return cur;
    }
};
