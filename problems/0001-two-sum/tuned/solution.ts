// @algo Two bit filters instead of a hash table: the first one leaves about 4 % of the numbers as candidates, the second one only the pair we are looking for
// @in nums Int32Array = Int32Array.from($)
const SHIFT = 32 - 18, MUL1 = 0x9E3779B9 | 0, MUL2 = 0xC2B2AE3D | 0;
const filter = new Int32Array(1 << 13), cand = new Int32Array(10000); // kept between calls

function twoSum(nums: Int32Array, target: number): number[] {
    let m = 0, left = 0;
    filter.fill(0);
    for (let i = 0; i < nums.length; i++) {
        const h = Math.imul(nums[i], MUL1) >>> SHIFT;
        filter[h >> 5] |= 1 << h; // shifts use the low 5 bits only
    }
    for (let i = 0; i < nums.length; i++) { // branch-free: keep i if the filter may contain its complement
        const h = Math.imul((target - nums[i]) | 0, MUL1) >>> SHIFT;
        cand[m] = i;
        m += (filter[h >> 5] >> h) & 1;
    }

    filter.fill(0);
    for (let k = 0; k < m; k++) {
        const h = Math.imul(nums[cand[k]], MUL2) >>> SHIFT;
        filter[h >> 5] |= 1 << h;
    }
    for (let k = 0; k < m; k++) {
        const h = Math.imul((target - nums[cand[k]]) | 0, MUL2) >>> SHIFT;
        cand[left] = cand[k];
        left += (filter[h >> 5] >> h) & 1;
    }

    for (let b = 1; b < left; b++) {
        for (let a = 0; a < b; a++) {
            if (nums[cand[a]] + nums[cand[b]] === target) return [cand[a], cand[b]];
        }
    }
    return [];
}
