int maxProfit(int* prices, int pricesSize) {
    int lowest = prices[0], best = 0;
    for (int i = 0; i < pricesSize; i++) {
        if (prices[i] < lowest) lowest = prices[i];
        if (prices[i] - lowest > best) best = prices[i] - lowest;
    }
    return best;
}
