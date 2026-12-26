class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        vector<int> res(temperatures.size());
        vector<int> stack;  // days still waiting for a warmer one
        for (int i = 0; i < (int)temperatures.size(); ++i) {
            while (!stack.empty() && temperatures[stack.back()] < temperatures[i]) {
                res[stack.back()] = i - stack.back();
                stack.pop_back();
            }
            stack.push_back(i);
        }
        return res;
    }
};
