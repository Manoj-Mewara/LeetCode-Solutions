class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        d_sum = 0
        nd_sum = 0
        for i in range(1, n + 1):
            if i % m == 0:
                d_sum += i
            else:
                nd_sum += i
        return nd_sum - d_sum
