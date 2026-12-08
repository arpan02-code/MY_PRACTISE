class Solution:
    def maxArea(self, height: list[int]) -> int:
        # optimal appraoch 
        n = len(height)
        max_water=0

        l = 0
        r= n-1

        while l<r:
            w= r-l

            if height[l] < height[r]:
                max_water = max(max_water , w*height[l])
                l += 1

            else:
                max_water = max(max_water , w* height[r])
                r -= 1
        return max_water

        
        
        
        
        
        
        
        
        
        
        
        # brute force approach 



        '''n = len(height)
        max_water = 0 

        for i in range(n):
            for j in range(i+1 ,n):
                width = j-i
                curr_height = min(height[i],height[j])
                max_water = max(max_water ,width*curr_height)
        return max_water
        '''