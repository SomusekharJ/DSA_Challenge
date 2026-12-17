class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        prefix_sum = []
        prefix = 0
        for i in range(len(nums)):
            prefix += nums[i]
            prefix_sum.append(prefix)
        
        curr_sum = 0
        res = 0
        for i in range(len(nums)-1):
            curr_sum += nums[i]
            if curr_sum >= prefix - prefix_sum[i]:
                res += 1
        
        return res

        