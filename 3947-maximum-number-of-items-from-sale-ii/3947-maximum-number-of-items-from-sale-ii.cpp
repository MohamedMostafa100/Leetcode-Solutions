class Solution {
public:
    int maximumSaleItems(vector<vector<int>>& items, int budget) {
        int res = 0;
        int maxDiv = 0;
        unordered_map<int, int> divisors;
        unordered_map<int, int> freqs;
        for (int i = 0; i < items.size(); i++) {
            freqs[items[i][0]]++;
            maxDiv = max(maxDiv, items[i][0]);
        }
        for (auto it : freqs) {
            int start = it.first;
            divisors[start] = it.second;
            for (int i = start + start; i <= maxDiv; i += start) {
                divisors[start] += freqs[i];
            }
            divisors[start] = max(divisors[start] - 1, 0);
        }
        cout << divisors[2];
        sort(items.begin(), items.end(), [](vector<int>& a, vector<int>&b){
            return a[1] < b[1];
        });
        for(int i = 0; i < items.size(); i++)
        {
            int numDiv = divisors[items[i][0]];
            int price = items[i][1];
            if(price > items[0][1] * 2)
            {
                break;
            }
            if(numDiv == 0)
            {
                continue;
            }
            int copies = min(budget / price, numDiv);
            res += copies * 2;
            budget -= copies * price;
            if(budget < price)
            {
                break;
            }
        }
        res += (budget / items[0][1]);
        return res;
    }
};