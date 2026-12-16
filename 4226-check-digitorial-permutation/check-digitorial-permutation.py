class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:

        real = n
        result = 0

        while n > 0:

            d = n % 10
            result = result + math.factorial(d)
            n = n // 10

        return sorted(str(real)) == sorted(str(result))