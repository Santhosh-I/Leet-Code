class Solution:
    def triangleType(self, nums: List[int]) -> str:
        a = nums[0]
        b = nums[1]
        c = nums[2]

        if a == b == c:
            return "equilateral"
        
        elif a+b > c and a+c > b and b+c > a and (a == b or b == c or a == c):
            return "isosceles"

        elif a+b > c and a+c > b and b+c > a:
            return "scalene"

        else:
            return "none"
        