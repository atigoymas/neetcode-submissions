class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [0] * n
        ans = 0
        res = 0
        dp[0] = nums[0]
        for i in range(1, n):
            if i <=1 :
                pick = nums[i]
            pick = nums[i] + dp[i-2]
            not_pick = 0 + dp[i-1]
            dp[i] = max(pick, not_pick)
        return dp[n-1]
            

        