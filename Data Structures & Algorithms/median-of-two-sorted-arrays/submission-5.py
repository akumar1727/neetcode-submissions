class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1)> len(nums2):
            A = nums2
            B = nums1
        else:
            A= nums1
            B = nums2
        L = 0
        R = len(A)
        totallen= len(A)+len(B)
        half = (totallen)//2

        while L<=R:
            mid = (L+R)//2
            #print(L,R,mid)
            if mid-1 >= 0:
                A_left_most = A[mid-1]
            else:
               A_left_most = float("-inf")
            if half-mid-1 >= 0:
                B_left_most = B[half-mid-1]
            else:
                B_left_most = float("-inf")
            if mid < len(A):
                A_right_least= A[mid]
            else:
                 A_right_least= float("inf")
            if half-mid < len(B):
                B_right_least = B[half-mid]
            else:
                B_right_least = float("inf")
            if A_left_most > B_right_least:
                R= mid -1
            elif B_left_most > A_right_least:
                L = mid + 1
            else:
                if totallen%2 == 0:
                    return (max(A_left_most, B_left_most) + min(A_right_least, B_right_least))/2
                else:
                    return min(A_right_least,B_right_least)
                


        