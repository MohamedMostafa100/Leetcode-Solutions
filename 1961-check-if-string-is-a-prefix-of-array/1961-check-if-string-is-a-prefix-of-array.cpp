class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        int n = s.length();
        int i = 0;
        for(int j = 0; j < words.size(); j++)
        {
            if(n - i < words[j].length())
            {
                return false;
            }
            for(int k = 0; k < words[j].length(); k++)
            {
                if(s[i] != words[j][k])
                {
                    return false;
                }
                i++;
            }
            if(i == n)
            {
                break;
            }
        }
        if(i < n)
        {
            return false;
        }
        return true;
    }
};