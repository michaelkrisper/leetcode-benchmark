// @algo XOR with SIMD: 32 numbers per step in four AVX2 registers
#include <immintrin.h>

int singleNumber(int* nums, int numsSize) {
    __m256i acc[4] = {0};
    int i = 0;
    for (; i + 32 <= numsSize; i += 32)
        for (int k = 0; k < 4; k++)
            acc[k] = _mm256_xor_si256(acc[k], _mm256_loadu_si256((const __m256i*)(nums + i + 8 * k)));
    __m256i all = acc[0] ^ acc[1] ^ acc[2] ^ acc[3];
    int res = 0;
    for (int k = 0; k < 8; k++) res ^= ((int*)&all)[k];
    for (; i < numsSize; i++) res ^= nums[i];
    return res;
}
