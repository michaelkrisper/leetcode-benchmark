/**
 * @param {number[]} prices
 * @return {number}
 */
var maxProfit = function (prices) {
    let lowest = prices[0], best = 0;
    for (let i = 0; i < prices.length; i++) {
        lowest = Math.min(lowest, prices[i]);
        best = Math.max(best, prices[i] - lowest);
    }
    return best;
};
