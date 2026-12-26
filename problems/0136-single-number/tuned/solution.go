// @algo XOR with SIMD: 32 numbers per step in four AVX2 registers (package simd/archsimd)
// @in nums []int32 = lcInt32s($)

import "simd/archsimd"

func singleNumber(nums []int32) int {
	var a, b, c, d archsimd.Int32x8
	for ; len(nums) >= 32; nums = nums[32:] {
		a = a.Xor(archsimd.LoadInt32x8(nums))
		b = b.Xor(archsimd.LoadInt32x8(nums[8:]))
		c = c.Xor(archsimd.LoadInt32x8(nums[16:]))
		d = d.Xor(archsimd.LoadInt32x8(nums[24:]))
	}
	var lanes [8]int32
	a.Xor(b).Xor(c.Xor(d)).StoreArray(&lanes)
	res := int32(0)
	for _, x := range lanes {
		res ^= x
	}
	for _, x := range nums {
		res ^= x
	}
	return int(res)
}
