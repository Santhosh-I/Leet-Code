class Solution:
    def subtractProductAndSum(self, n: int) -> int:

        sums = 0
        product = 1

        while n > 0:
            d = n % 10
            sums = sums + d
            product = product * d
            n = n // 10

        return product - sums  
        