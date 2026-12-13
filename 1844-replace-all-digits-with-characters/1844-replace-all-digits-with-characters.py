class Solution:
    def replaceDigits(self, s: str) -> str:
        alpha = "abcdefghijklmnopqrstuvwxyz"
        ans = ""
        for i in range(len(s)):
            if i % 2 == 0:
                ans += s[i]
            else:   # we can replace odd index number with upcoming alphabate
                pos = alpha.index(s[i - 1]) + int(s[i])
                ans += alpha[pos]
        return ans
