# @algo Big integers instead of a loop: XORs 8 blocks of 3750 numbers each, then folds the result in half again and again
# @in nums = array.array("i", $)
import array


class Solution:
    def singleNumber(self, nums: array.array) -> int:
        data = memoryview(nums).cast("B")
        n = (len(nums) + 7) // 8
        x = 0
        for i in range(0, len(data), 4 * n):
            x ^= int.from_bytes(data[i:i + 4 * n], "little")
        while n > 1:
            n = (n + 1) // 2
            x = (x >> 32 * n) ^ (x & (1 << 32 * n) - 1)
        return x - (x >> 31 << 32)
