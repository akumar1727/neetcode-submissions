# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        final = []
        if root == None:
            return []
        queue = deque()
        queue.append(root)
        levellen = 1
        while queue:
            arr = []
            nextlevellen = 0
            for i in range(len(queue)):
                popped = queue.popleft()
                arr.append(popped.val)
                if popped.left:
                    nextlevellen+=1
                    queue.append(popped.left)
                if popped.right:
                    nextlevellen += 1
                    queue.append(popped.right)
            levellen = nextlevellen
            final.append(arr)
        return final



        