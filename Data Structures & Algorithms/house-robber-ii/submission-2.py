class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        nums1 = nums[1:]
        nums2 = nums[:-1]
        def return_max(arr):
            n = len(arr)
            dp = [0] * n
            for i in range(n):
                if i <= 1:
                    pick = arr[i]
                else:
                    pick = arr[i] + dp[i-2]
                not_pick = dp[i-1]
                dp[i] = max(pick, not_pick)
            return dp[-1]
        return max(return_max(nums1), return_max(nums2))
            

            
        