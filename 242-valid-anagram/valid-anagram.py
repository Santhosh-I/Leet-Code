class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s = list(s)

        if len(s) == len(t):

            for i in s:
                if i in t:
                    t = t.replace(i,"",1)
            return t == ""

        else:
            return False