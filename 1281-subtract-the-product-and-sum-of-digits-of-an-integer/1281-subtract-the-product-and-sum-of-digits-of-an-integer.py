class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1             # Multiply with 1, gets the same value
        total = 0
        for i in str(n):
            d = int(i)          # Conversation of str to int
            product *= d
            total += d
        return product - total
        