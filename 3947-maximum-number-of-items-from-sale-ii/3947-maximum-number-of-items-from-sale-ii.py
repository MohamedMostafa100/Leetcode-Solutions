class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        res = 0
        maxDiv = 0
        freqs = {}
        for f, p in items:
            freqs[f] = freqs.get(f, 0) + 1
            maxDiv = max(maxDiv, f)
        for k in freqs.keys():
            for i in range(k + k, maxDiv + 1, k):
                freqs[k] += freqs.get(i, 0)
        items.sort(key= lambda x: x[1])
        minPrice = items[0][1]
        for f, p in items:
            numDiv = max(freqs[f] - 1, 0)
            if p > minPrice * 2:
                break
            if numDiv == 0:
                continue
            c = min(budget // p, numDiv)
            res += c * 2
            budget -= c * p
            if budget < p:
                break
        res += (budget // minPrice)
        return res