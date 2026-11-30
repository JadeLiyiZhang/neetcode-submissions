class Solution:
    def longestPalindrome(self, s: str) -> str:
        # dp[i][j]: if s[i:j + 1] is a palindrome
        dp = [[False] * len(s) for _ in range(len(s))]
        count = float('-inf')
        res = ''
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if s[i] == s[j]:
                    if j - i <= 1:
                        dp[i][j] = True
                    else:
                        dp[i][j] = dp[i + 1][j - 1]
                if dp[i][j] and j - i + 1 > count:
                    count = j - i + 1
                    res = s[i:j + 1]
        return res
