# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.inDict = {}
        self.preIdx = 0
        self.inIdx = 0
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # for i in range(len(inorder)):
        #     self.inDict[inorder[i]] = i
        
        return self.build(preorder,inorder, float("inf"))

    def build(self,preorder,inorder,stop):
        # if inIdxR - inIdxL < 0:
        #     #self.preIdx -= 1
        #     return None
        # if inIdxR-inIdxL == 0:
        #     node = TreeNode(inorder[inIdxL])
        #     return node
        if self.preIdx >= len(preorder):
            return None
        if inorder[self.inIdx] == stop:
            self.inIdx += 1
            return None
        else:
            node = TreeNode(preorder[self.preIdx])
            #nodeIdx = self.inDict[preorder[self.preIdx]]
            self.preIdx += 1
            node.left = self.build(preorder,inorder,node.val)
            #self.preIdx += 1
            node.right = self.build(preorder,inorder,stop)
            return node

        