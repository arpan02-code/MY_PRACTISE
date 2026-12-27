class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        prefix=[0]
        for x in nums:
            num=prefix[-1]+x

            prefix.append(num)
        
        freq={}
        count =0

        for p in prefix:
            count+= freq.get(p-k,0)
            freq[p]=freq.get(p,0)+1
        return count
