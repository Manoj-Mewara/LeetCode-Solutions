class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        # st1 = nums[n:]
        # st2 = nums[:-n]
        l1 = []
        for i in range(n):          # It will half of list.
            l1.append(nums[i])      # Append in the correct order
            l1.append(nums[i + n])
        return l1

            


