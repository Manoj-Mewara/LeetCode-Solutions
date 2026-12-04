class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()         # Sort the nums.
        max_sum = 0
        n = len(nums)
        for i in range(n // 2): # Loop runs till half of length
            pair_sum = nums[i] + nums[-1 - i]   # The min sum of small num + big num.
            if pair_sum > max_sum:      # If pair_sum is max.
                max_sum = pair_sum
        return max_sum
            
        