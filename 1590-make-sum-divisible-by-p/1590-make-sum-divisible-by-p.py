class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        res = len(nums)
        hashmap = {0:-1}
        prefix = 0
        target = sum(nums) % p
        if target == 0:
            return 0

        for i in range(len(nums)):
            prefix += nums[i]
            rem = prefix % p
            needed = (rem - target) % p
            if needed in hashmap:
                res = min(res,i - hashmap[needed])
            hashmap[rem] = i

        return res if res < len(nums) else -1


        