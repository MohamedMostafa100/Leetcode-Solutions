class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        zeroCount = 0
        for num in nums:
            if num == 0:
                zeroCount += 1
        if len(nums) - zeroCount <= 1:
            return 0
        nums.sort()
        return max(10**5 * abs(nums[-2]) * abs(nums[-1]), 10**5 * abs(nums[0]) * abs(nums[1]), 10**5 * abs(nums[0]) * abs(nums[-1]))