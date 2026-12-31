# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.prev = float("-inf")
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root==None:
            return True
        else:
            left = self.isValidBST(root.left)
            if left == False:
                return False
            if self.prev < root.val:
                self.prev = root.val
                
                return self.isValidBST(root.right)
            else:
                return False
            




        