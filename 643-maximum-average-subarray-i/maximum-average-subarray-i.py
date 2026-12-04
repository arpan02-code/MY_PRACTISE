class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l= 0 
        curr_sum =0 
        max_sum= float('-inf') 

        for r in range(len(nums)):
            curr_sum += nums[r]

            # if len of subarray greater then k 
            if r-l + 1 > k :
                curr_sum -= nums[l]
                l += 1
            # if len od subarray == k then we have to give the answer
            if r-l+1 ==k:
                max_sum = max(curr_sum , max_sum)

        return max_sum / k 
        