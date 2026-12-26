// @algo One block copy (memmove) with a buffer for the smaller part instead of reversing three times
class Solution {
    array<int, 50000> saved;

public:
    void rotate(vector<int>& nums, int k) {
        int back = k % nums.size(), front = nums.size() - back;
        if (back <= front) {
            copy(nums.end() - back, nums.end(), saved.begin());
            copy_backward(nums.begin(), nums.end() - back, nums.end());
            copy_n(saved.begin(), back, nums.begin());
        } else {
            copy_n(nums.begin(), front, saved.begin());
            copy(nums.begin() + front, nums.end(), nums.begin());
            copy_n(saved.begin(), front, nums.end() - front);
        }
    }
};
