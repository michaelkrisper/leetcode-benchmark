// @algo Two simple passes up to the highest bar instead of two pointers; typed array
// @in height Int32Array = Int32Array.from($)
function trap(height: Int32Array): number {
    let top = 0;
    for (let i = 0; i < height.length; i++) if (height[i] > top) top = height[i];
    let water = 0, i = 0;
    for (let level = 0; level < top; i++) {
        const h = height[i];
        if (h > level) level = h;
        water += level - h;
    }
    for (let j = height.length - 1, level = 0; j >= i; j--) {
        const h = height[j];
        if (h > level) level = h;
        water += level - h;
    }
    return water;
}
