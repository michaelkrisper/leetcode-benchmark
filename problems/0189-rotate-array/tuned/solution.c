// @algo One block copy (memmove) with a buffer for the smaller part instead of reversing three times
void rotate(int* nums, int numsSize, int k) {
    static int saved[50000];
    int back = k % numsSize, front = numsSize - back;
    if (back <= front) {
        memcpy(saved, nums + front, back * sizeof(int));
        memmove(nums + back, nums, front * sizeof(int));
        memcpy(nums, saved, back * sizeof(int));
    } else {
        memcpy(saved, nums, front * sizeof(int));
        memmove(nums, nums + front, back * sizeof(int));
        memcpy(nums + back, saved, front * sizeof(int));
    }
}
