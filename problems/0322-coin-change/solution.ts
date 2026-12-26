function coinChange(coins: number[], amount: number): number {
    const fewest: number[] = new Array(amount + 1).fill(amount + 1);
    fewest[0] = 0;
    for (const coin of coins) {
        for (let i = coin; i <= amount; i++) fewest[i] = Math.min(fewest[i], fewest[i - coin] + 1);
    }
    return fewest[amount] <= amount ? fewest[amount] : -1;
}
