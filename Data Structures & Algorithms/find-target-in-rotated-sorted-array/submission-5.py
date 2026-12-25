class Solution:
    def search(self, nums: List[int], target: int) -> int:

        #find min then do sort idk

        if len(nums)==1:
            if nums[0] == target:
                return 0
            else:
                return -1

        L = 0
        R = len(nums) - 1
        #find min
        minindex=0
        minn = 2000
        while L<=R:
            mid = ((R-L)//2) + L
            if  nums[mid] <= nums[R]:
                minn = min(minn,nums[mid])
                if minn == nums[mid]:
                    minindex = mid
                R = mid - 1
            else:
                L = mid +1
        #print(minindex)

        if target <= nums[len(nums)-1]:
            L=minindex
            R=len(nums)-1
        else:
            L = 0
            R = minindex-1
        
        while L<=R:
            mid = ((R-L)//2) + L
            if target > nums[mid]:
                L=mid+1
            elif target < nums[mid]:
                R=mid-1
            else:
                return mid
        return -1




        