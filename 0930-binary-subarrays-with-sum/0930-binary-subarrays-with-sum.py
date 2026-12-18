class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        res = 0
        prefix = 0
        hashmap = {0:1}
        for i in range(len(nums)):
            prefix += nums[i]
            rem = prefix - goal
            if rem in hashmap:
                res += hashmap.get(rem,0)
            hashmap[prefix] = hashmap.get(prefix,0) + 1
        return res