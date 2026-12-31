# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.isvalid(root,float("-inf"),float("inf"))
    
    def isvalid(self, root,lowerlimit, upperlimit):
        if root == None:
            return True
        else:
            if lowerlimit < root.val < upperlimit:
                return self.isvalid(root.left,lowerlimit,root.val) and self.isvalid(root.right,root.val,upperlimit)
            else:
                return False

        