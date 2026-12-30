# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p==None and q== None:
            return True
        if p==None or q == None:
            return False
        qstack = [p]
        pstack = [q]

        while qstack and pstack:
            pnode = pstack.pop()
            qnode = qstack.pop()
            if (pnode == None and qnode != None) or (pnode != None and qnode == None):
                return False
            if pnode and qnode and pnode.val != qnode.val:
                return False
            if pnode and qnode:
                qstack.append(qnode.left)
                qstack.append(qnode.right)
                pstack.append(pnode.left)
                pstack.append(pnode.right)
            
        return True
        