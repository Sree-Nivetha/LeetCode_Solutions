class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        d = {}
        for i in range(len(nums)):
            ans = target - nums[i]
            if ans in d:
                return [i,d[ans]]
            else:
                d[nums[i]] = i