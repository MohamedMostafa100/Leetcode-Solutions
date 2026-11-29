class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        dp = [[-1 for _ in range(budget + 1)] for _ in range(len(items))]
        maxDiv = 0
        mn = float('inf')
        freqs = {}
        divs = {}
        for f, p in items:
            freqs[f] = freqs.get(f, 0) + 1
            maxDiv = max(maxDiv, f)
            mn = min(mn, p)
        for k in freqs.keys():
            divs[k] = freqs[k]
            for i in range(k + k, maxDiv + 1, k):
                divs[k] += freqs.get(i, 0)
            divs[k] = max(divs[k] - 1, 0)
        def solve(i: int, curBudget: int) -> int:
            if i == len(items):
                return curBudget // mn
            if dp[i][curBudget] == -1:
                dp[i][curBudget] = 0
                cur = 0
                if curBudget >= items[i][1]:
                    cur = divs[items[i][0]] + 1
                    cur += solve(i + 1, curBudget - items[i][1])
                    dp[i][curBudget] = max(dp[i][curBudget], cur)
                cur = solve(i + 1, curBudget)
                dp[i][curBudget] = max(dp[i][curBudget], cur)
            return dp[i][curBudget]
        return solve(0, budget)