class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        vector<int> fewest(amount + 1, amount + 1);
        fewest[0] = 0;
        for (int coin : coins) {
            for (int i = coin; i <= amount; ++i) fewest[i] = min(fewest[i], fewest[i - coin] + 1);
        }
        return fewest[amount] <= amount ? fewest[amount] : -1;
    }
};
