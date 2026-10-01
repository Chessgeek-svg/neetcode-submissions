class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp = [[False for _ in range(len(s)+1)] for _ in range(len(p)+1)]
        dp[-1][-1] = True

        for i in range(len(p)-1, -1, -1):
            for j in range(len(s), -1, -1):
                match = j < len(s) and ((p[i] == s[j]) or (p[i] == '.'))
                
                if i+1 < len(p) and p[i+1] == "*":
                    dp[i][j] = dp[i+2][j]
                    if match:
                        dp[i][j] = dp[i][j] or dp[i][j+1]
                elif match:
                    dp[i][j] = dp[i+1][j+1]
        return dp[0][0]