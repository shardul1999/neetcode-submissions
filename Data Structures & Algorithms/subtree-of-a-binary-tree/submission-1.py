# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def issame(self,p: Optional[TreeNode], q: Optional[TreeNode])->bool:
        if p is None and q is None: return True
        elif p is None or q is None: return False
        elif p.val!=q.val: return False
        return self.issame(p.left,q.left)&self.issame(p.right,q.right)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None: return False
        return self.issame(root,subRoot) or self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)

        