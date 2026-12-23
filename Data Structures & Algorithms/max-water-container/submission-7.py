class Solution:
    def maxArea(self, heights: List[int]) -> int:
        p0 = 0
        p1 = len(heights)-1
        maxarea = 0
        while p0<p1:
            
            area = min(heights[p0],heights[p1])*(p1-p0)
            #print(p0,p1,area)
            maxarea = max(area,maxarea)
            #ifp0right = min(heights[p0+1],heights[p1])*(p1-p0+1)
            #ifp1left = min(heights[p0],heights[p1-1])*(p1-p0-1)
            if heights[p0]> heights[p1]:
                p1-=1
            else: #ifp1left > ifp0right:
                p0+=1
        return maxarea


        