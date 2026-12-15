class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        hashmap = {0:-1}
        max_length = 0
        prefix = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                nums[i] = -1
        
        for i in range(len(nums)):
            prefix += nums[i]
            if prefix in hashmap:
                max_length = max(max_length,(i - hashmap.get(prefix)))
            else:
                hashmap[prefix] = i
        
        return max_length