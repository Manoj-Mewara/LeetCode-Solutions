class Solution:
    def partitionString(self, s: str) -> int:
        s1 = set()
        count = 1               # If s has no duplicate, so count = 1
        for i in s:
            if i not in s1:
                s1.add(i)       # If not present, i add in s1.
            else:
                count += 1      # If preset.
                s1 = set()      # s1 will be empty if duplicate present
                s1.add(i)       # i add in empty s1
        return count            
                
        