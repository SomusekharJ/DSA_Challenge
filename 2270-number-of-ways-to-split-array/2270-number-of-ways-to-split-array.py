class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        prefix_total = sum(nums)
        curr_sum = 0
        res = 0
        for i in range(len(nums)-1):
            curr_sum += nums[i]
            if curr_sum >= prefix_total - curr_sum:
                res += 1
        return res

        