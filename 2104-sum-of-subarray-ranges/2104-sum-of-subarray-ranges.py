class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # n = len(nums)
        # sub = 0 
        # for i in range(n):
        #     for j in range(i+1,n+1):
        #         if len(nums[i:j]) == 1:
        #             continue
        #         else:
        #             sub += max(nums[i:j]) - min(nums[i:j])

        # return sub
        n = len(nums)
        total = 0

        for i in range(n):
            cur_min = cur_max = nums[i]
            for j in range(i + 1, n):
                if nums[j] < cur_min:
                    cur_min = nums[j]
                elif nums[j] > cur_max:
                    cur_max = nums[j]
                total += cur_max - cur_min

        return total