# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.maxx = float("-inf")
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ret = self.maxPathSumm(root)
        return (max(ret, self.maxx))
        
    def maxPathSumm(self,root):
        if root == None:
            return float("-inf")
        else:
            leftsum = self.maxPathSumm(root.left)
            rightsum  = self.maxPathSumm(root.right)
            returnVal = max(root.val,root.val + leftsum,root.val + rightsum)
            self.maxx = max(self.maxx, root.val + leftsum+rightsum,leftsum,rightsum)
            #print(returnVal,root.val,self.maxx)
            return returnVal
        
        
       
        