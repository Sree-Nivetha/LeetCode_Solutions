class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        nums1 = nums[:n]
        nums2 = nums[n:]
        j = 1
        for i in nums2:
            nums1.insert(j,i)
            j += 2

        return nums1