class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        result = []
        leftsum = 0
        rightsum = sum(nums)
        for i in range(len(nums)):
            rightsum -= nums[i]
            result.append(abs(leftsum - rightsum))
            leftsum += nums[i]
            
        return result 


        