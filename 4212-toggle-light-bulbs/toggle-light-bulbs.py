class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        final = []

        for i in bulbs:
            if i not in final:
                final.append(i)
            else:
                final.remove(i)

        return sorted(final)