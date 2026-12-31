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
        queue.append((root,1))
        while queue:
            popped = queue.popleft()
            if len(final) < popped[1]:
                final.append([popped[0].val])
            else:
                final[popped[1]-1].append(popped[0].val)
            if popped[0].left != None:
                queue.append((popped[0].left,popped[1]+1))
            if popped[0].right != None:
                queue.append((popped[0].right,popped[1]+1))
        return final
        