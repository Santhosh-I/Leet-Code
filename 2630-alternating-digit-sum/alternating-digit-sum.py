class Solution:
    def alternateDigitSum(self, n: int) -> int:

        n = str(n)
        add = []
        sub = []

        for i in range(len(n)):
            if i % 2 == 0:
                add.append(n[i])
            else:
                sub.append(n[i])

        return sum(map(int,add)) - sum(map(int,sub))
        