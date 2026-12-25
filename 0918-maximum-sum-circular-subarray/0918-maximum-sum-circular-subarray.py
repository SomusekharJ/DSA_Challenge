class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = sum(nums)
        max_length = nums[0]
        min_length = nums[0]
        currsum_max = nums[0]
        currsum_min = nums[0]
        for i in range(1,len(nums)):
            currsum_max = max(nums[i], currsum_max + nums[i % len(nums)])
            max_length = max(max_length,currsum_max)

            currsum_min = min(nums[i], currsum_min + nums[i % len(nums)])
            min_length = min(min_length,currsum_min)

        if max_length < 0:
            return max_length


        return max(max_length, (total - min_length))