class Solution:
    def trap(self, height: List[int]) -> int:
        leftmaxarr = [0]*len(height)
        leftmaxarr[0]=height[0]
        rightmaxarr = [0]*len(height)
        rightmaxarr[len(height)-1]=height[-1]
        for i in range(1,len(height)):
            leftmaxarr[i] = max(leftmaxarr[i-1],height[i])
        
        for i in range(len(height)-2,-1,-1):
            rightmaxarr[i] = max(rightmaxarr[i+1],height[i])
        
        rainwater = [0]*len(height)
        for i in range(1,len(height)-1):
            rainwater[i] = max(min(leftmaxarr[i-1],rightmaxarr[i+1])-height[i],0)
        
        #print(leftmaxarr,rightmaxarr,rainwater)
        
        return(sum(rainwater))

        

        