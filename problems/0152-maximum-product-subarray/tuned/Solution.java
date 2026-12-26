// @algo Runs from both ends in one loop: the best product always starts or ends at a border or a zero; no branches
class Solution {
    public int maxProduct(int[] nums) {
        int left = 1, right = 1, best = nums[0]; // products since the last zero from both ends
        for (int i = 0, j = nums.length - 1; j >= 0; i++, j--) {
            left *= nums[i];
            right *= nums[j];
            best = Math.max(best, Math.max(left, right));
            if (left == 0) left = 1;
            if (right == 0) right = 1;
        }
        return best;
    }
}
