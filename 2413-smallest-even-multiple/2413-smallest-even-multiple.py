class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n        # Because Even n is divisible by both.
        else:
            return n * 2    # But Odd n only divisible by itself, so we change in even