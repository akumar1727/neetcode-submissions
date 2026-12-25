class Solution:
    def findMin(self, nums: List[int]) -> int:
        L= 0
        R = len(nums)-1

        if nums[L] < nums[len(nums)-1]:
            return nums[L]
        res = 1001
        while L<=R:
            
            mid = ((R-L)//2)+L
            #print("begofloop",L,mid,R)
            if nums[mid] <= nums[R]:
                res = min(res,nums[mid])
                R = mid-1
            else:
                L=mid+1
            #print(L,R)
        return res
        