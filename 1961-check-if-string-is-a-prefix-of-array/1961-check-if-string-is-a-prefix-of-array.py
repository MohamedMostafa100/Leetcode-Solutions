class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        i = 0
        for word in words:
            if n - i < len(word):
                return False
            for ch in word:
                if ch != s[i]:
                    return False
                i += 1
            if i == n:
                break
        if i < n:
            return False
        return True
