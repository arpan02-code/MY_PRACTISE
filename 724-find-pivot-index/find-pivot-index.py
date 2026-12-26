class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total =sum(nums)
        l_s = 0

        for i , x in enumerate(nums):
            if l_s == total-l_s - x:
                return i
            l_s+=x
        return -1