class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        count = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):   
                if nums[i] == nums[j]:          # If good pair
                    count += 1                  # So count it
        return count
           

