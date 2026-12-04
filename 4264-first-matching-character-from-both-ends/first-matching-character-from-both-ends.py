class Solution:
    def firstMatchingIndex(self, s: str) -> int:

        n = len(s)

        if n == 1:
            return 0

        for i in range(round(n/2) + 1):
            if s[i] == s[n - i - 1]:
                return i
        else:
            return -1