class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        runningSums = []
        for i in range(len(nums)):
            runningSums.append(sum(nums[0:i+1]))
        return runningSums