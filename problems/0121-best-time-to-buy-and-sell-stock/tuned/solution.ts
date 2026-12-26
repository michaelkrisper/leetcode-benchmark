// @algo Typed array and two rarely taken comparisons instead of a minimum and a maximum per day
// @in prices Int32Array = Int32Array.from($)
function maxProfit(prices: Int32Array): number {
    let low = prices[0], enough = low; // a price above enough = low + best is a better profit
    for (let i = 0; i < prices.length; i++) {
        const p = prices[i];
        if (p > enough) {
            enough = p;
        } else if (p < low) {
            enough -= low - p;
            low = p;
        }
    }
    return enough - low;
}
