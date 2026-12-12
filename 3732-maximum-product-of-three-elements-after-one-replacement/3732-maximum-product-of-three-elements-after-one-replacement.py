class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        zeroCount = 0
        max1 = float('-inf')
        max1Idx = -1
        max2 = float('-inf')
        for i, num in enumerate(nums):
            if num == 0:
                zeroCount += 1
            if abs(num) > max1:
                max1 = abs(num)
                max1Idx = i
        if len(nums) - zeroCount <= 1:
            return 0
        for i, num in enumerate(nums):
            if abs(num) > max2 and i != max1Idx:
                max2 = abs(num)
        return 10**5 * max1 * max2