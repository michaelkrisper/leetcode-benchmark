int coinChange(int* coins, int coinsSize, int amount) {
    int* fewest = malloc((amount + 1) * sizeof(int));
    fewest[0] = 0;
    for (int i = 1; i <= amount; i++) fewest[i] = amount + 1;
    for (int c = 0; c < coinsSize; c++) {
        for (int i = coins[c]; i <= amount; i++) {
            int count = fewest[i - coins[c]] + 1;
            if (count < fewest[i]) fewest[i] = count;
        }
    }
    int res = fewest[amount] <= amount ? fewest[amount] : -1;
    free(fewest);
    return res;
}
