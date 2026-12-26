// @algo Looks back from the end with a bit mask of the temperatures that are still visible: the next warmer day is the lowest set bit, one step per day instead of an unpredictable stack loop
// @in temperatures Int32Array = Int32Array.from($)
// @out = Array.from($)
function dailyTemperatures(temperatures: Int32Array): Int32Array {
    const day = new Int32Array(72); // next day with each temperature - 30; place 71: no warmer day
    let a = 0, b = 0, c = 1 << 71 - 64; // temperatures that a day before could be waiting for
    const res = new Int32Array(temperatures.length);
    for (let i = temperatures.length - 1; i >= 0; i--) {
        const t = temperatures[i] - 30, bit = 1 << (t & 31), above = -2 << (t & 31);
        day[71] = i;
        if (t < 32) a &= above;
        else if (t < 64) a = 0, b &= above;
        else a = b = 0, c &= above;
        const next = a !== 0 ? 31 - Math.clz32(a & -a) : b !== 0 ? 63 - Math.clz32(b & -b) : 95 - Math.clz32(c & -c);
        res[i] = day[next] - i;
        if (t < 32) a |= bit;
        else if (t < 64) b |= bit;
        else c |= bit;
        day[t] = i;
    }
    return res;
}
