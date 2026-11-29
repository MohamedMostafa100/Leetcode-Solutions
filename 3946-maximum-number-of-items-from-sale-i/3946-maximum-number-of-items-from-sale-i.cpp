class Solution {
public:
    int maximumSaleItems(vector<vector<int>>& items, int budget) {
        vector<vector<int>> dp(items.size(), vector<int>(budget + 1, -1));
        int mn = INT_MAX;
        unordered_map<int, int> divisors;
        for(int i = 0; i < items.size(); i++)
        {
            for(int j = 0; j < items.size(); j++)
            {
                if(i != j && items[j][0] % items[i][0] == 0)
                {
                    divisors[i]++;
                }
            }
            mn = min(mn, items[i][1]);
        }
        return solve(items, dp, divisors, 0, budget, mn);
    }
private:
    int solve(vector<vector<int>>& items, vector<vector<int>>& dp, unordered_map<int, int>& divisors, int i, int budget, int& mn)
    {
        if(i == items.size())
        {
            return budget / mn;
        }
        if(dp[i][budget] == -1)
        {
            dp[i][budget] = 0;
            int cur = 0;
            if(budget - items[i][1] >= 0)
            {
                cur = divisors[i] + 1;
                cur += solve(items, dp, divisors, i + 1, budget - items[i][1], mn);
                dp[i][budget] = max(dp[i][budget], cur);
            }
            cur = solve(items, dp, divisors, i + 1, budget, mn);
            dp[i][budget] = max(dp[i][budget], cur);
        }
        return dp[i][budget];
    }
};