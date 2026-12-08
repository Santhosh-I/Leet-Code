class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        
        count = 0

        for i in s:
            if i == letter:
                count += 1

        percentage = floor(count / len(s) * 100)

        return percentage