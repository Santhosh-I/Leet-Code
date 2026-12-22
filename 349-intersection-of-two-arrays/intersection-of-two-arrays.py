class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:

        # return (list(set(nums1) & set(nums2)))

        res = []

        for i in nums1:
            if i in nums2:
                res.append(i)

        return list(set(res))

        
        