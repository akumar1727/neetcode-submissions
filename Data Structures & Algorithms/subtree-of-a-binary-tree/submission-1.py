# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self,root1,root2):
        if root1 == None and root2 == None:
            return True
        if root1 == None or root2 == None:
            return False
        else:
            if root1.val == root2.val and self.isSameTree(root1.right,root2.right) and self.isSameTree(root1.left,root2.left):
                return True
            return False
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        stack = [root]
        while stack:
            popped = stack.pop()
            #print(popped.val)
            if self.isSameTree(popped,subRoot):
                return True
            if popped.left:
                stack.append(popped.left)
            if popped.right:
                stack.append(popped.right)
        return False


        