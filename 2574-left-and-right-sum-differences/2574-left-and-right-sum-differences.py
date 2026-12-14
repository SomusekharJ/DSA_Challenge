class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        leftsum = [0] * len(nums)
        rightsum = [0] * len(nums)
        prefix[0] = nums[0]
        for i in range(1,len(nums)):
            prefix[i] = prefix[i - 1] + nums[i]

        total = sum(nums)
        result = []
        for i in range(len(nums)):
            leftsum[i] = prefix[i] - nums[i]
            rightsum[i] = total - prefix[i]
            result.append(abs(leftsum[i] - rightsum[i]))
        
        return result 


        