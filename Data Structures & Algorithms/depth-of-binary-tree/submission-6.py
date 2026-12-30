# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        maxdepth = 1
        stack = []
        stack.append((root,1))
        while stack:
            popped = stack.pop()
            maxdepth = max(maxdepth, popped[1])
            node = popped[0]
            if node.right:
                stack.append((node.right,popped[1]+1))
            if node.left:
                stack.append((node.left,popped[1]+1))
        return maxdepth







        