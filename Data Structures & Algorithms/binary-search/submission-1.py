class Solution:
    def search(self, nums: List[int], target: int) -> int:
        nums.sort()
        print(nums)
        L=0
        R= len(nums)-1

        while L<=R and L<len(nums) and R < len(nums):
            mid = int((L+R)/2)
            if target > nums[mid]:
                L= mid +1
            elif target < nums[mid]:
                R = mid - 1
            elif target == nums[mid]:
                return mid
        return -1