class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hashmap = {0:1}
        res = 0
        prefix = 0
        for i in range(len(nums)):
            prefix += nums[i]
            if prefix - k in hashmap:
                res += hashmap[prefix - k]
            hashmap[prefix] = hashmap.get(prefix,0) + 1
        
        return res

        