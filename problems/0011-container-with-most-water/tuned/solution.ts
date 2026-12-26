// @algo Skips all lines from the shorter border on that are not higher: they cannot improve the area; the jump is well predicted
// @in height Int32Array = Int32Array.from($)
function maxArea(height: Int32Array): number {
    let l = 0, r = height.length - 1, best = 0;
    while (l < r) {
        const low = Math.min(height[l], height[r]);
        best = Math.max(best, low * (r - l));
        if (height[l] === low) while (l < r && height[l] <= low) l++;
        else while (l < r && height[r] <= low) r--;
    }
    return best;
}
