// @algo Runs from both ends in one loop: the best product always starts or ends at a border or a zero; no branches
int maxProduct(int* nums, int numsSize) {
    int left = 0, right = 0, best = nums[0];  // products since the last zero from both ends
    for (int i = 0, j = numsSize - 1; j >= 0; i++, j--) {
        left = (left + !left) * nums[i];
        right = (right + !right) * nums[j];
        int larger = left > right ? left : right;
        best = larger > best ? larger : best;
    }
    return best;
}
