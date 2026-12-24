class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        target = sum(nums)//2

        if sum(nums) % 2 != 0:
            return False
        
        dp = [[False] * (target+1) for _ in range(n)]

        for i in range(n):
            dp[i][0] = True
        if nums[0] <= target:
            dp[0][nums[0]] = True

        for i in range(1, n):
            for j in range(1, target+1):
                not_take = dp[i-1][j]
                take = False
                if nums[i] <= j:
                    take = dp[i-1][j-nums[i]]
                dp[i][j] = take or not_take
        return dp[n-1][target]

