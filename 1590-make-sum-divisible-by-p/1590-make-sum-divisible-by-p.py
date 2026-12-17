class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        res = len(nums)
        hashmap = {0:-1}
        prefix = 0
        target = sum(nums) % p
        if target == 0:
            return 0

        for i in range(len(nums)):
            prefix = (prefix + nums[i]) % p
            needed = (prefix - target + p) % p
            if needed  in hashmap:
                res = min(res,i - hashmap[needed])
            hashmap[prefix] = i

        return res if res < len(nums) else -1


        