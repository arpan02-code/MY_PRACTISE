class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l =0 
        max_len=0
        dic={}

        for i , ch in enumerate(s):
            if ch in dic and dic[ch] >= l:
                l = dic[ch]+1
            
            dic[ch]= i 

            max_len=max(max_len , i-l+1)
        return max_len