class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        prefix = 0
        hashmap = {0:-1}
        for i in range(len(nums)):
            prefix += nums[i]
            rem = prefix % k
            if rem in hashmap:
                if i - hashmap.get(rem,0) >= 2:
                    return True
            else:
                hashmap[rem] = i
        
        return False