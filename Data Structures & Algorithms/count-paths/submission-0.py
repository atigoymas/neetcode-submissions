class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n)] for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    dp[r][c] = 1
                else:
                    l, d = 0, 0
                    if r > 0:
                        l = dp[r-1][c]
                    if c > 0:
                        d = dp[r][c-1]
                    dp[r][c] = l + d               
        return dp[m-1][n-1]

        