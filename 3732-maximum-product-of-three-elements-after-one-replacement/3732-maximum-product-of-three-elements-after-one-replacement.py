class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = float('-inf')
        max1Idx = -1
        max2 = float('-inf')
        for i, num in enumerate(nums):
            if abs(num) > max1:
                max1 = abs(num)
                max1Idx = i
        for i, num in enumerate(nums):
            if abs(num) > max2 and i != max1Idx:
                max2 = abs(num)
        return 10**5 * max1 * max2