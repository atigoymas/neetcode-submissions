class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n)] for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    dp[r][c] = 1
                else:
                    up, left = 0, 0
                    if r > 0:
                        up = dp[r-1][c]
                    if c > 0:
                        left = dp[r][c-1]
                    dp[r][c] = up + left               
        return dp[m-1][n-1]

        