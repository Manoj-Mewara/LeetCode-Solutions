class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        
        sum = 0                 
        safe_sum = 0                    # for previous
        for i in range(len(bank)):
            count = bank[i].count("1")
            if count != 0:              # If 1's count is zero, so don't run
                sum = sum + count * safe_sum    # previous multiply with current. 
                safe_sum = count            # safe_sum becomes prev. floor's camera
        return sum
        