class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        for i in range(len(nums)):
            nums[i] = nums[i] % 2
            
        res = 0
        prefix = 0
        hashmap = {0:1}
        for i in range(len(nums)):
            prefix += nums[i]
            remaining = prefix - k
            if remaining in hashmap:
                res += hashmap.get(remaining,0)
            hashmap[prefix] = hashmap.get(prefix,0) + 1
        
        return res
        
