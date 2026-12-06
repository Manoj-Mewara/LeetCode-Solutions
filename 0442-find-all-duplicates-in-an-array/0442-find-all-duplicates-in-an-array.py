class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        l1 = []
        s1 = set()
        for i in nums:
            if i in s1:     # It i in s1, means it will 2nd time.
                l1.append(i)
            else:
                s1.add(i)
        return l1

                
            