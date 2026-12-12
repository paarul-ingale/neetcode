# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def check_subtree(n1,n2):
            if n1 is None and n2 is None:
                return True

            if n1 is None or n2 is None:
                return False
            
            if n1.val != n2.val:
                return False
            return check_subtree(n1.left , n2.left) and check_subtree(n1.right , n2.right)

        def subtree(n1,n2):
            if n1 is None or n2 is None:
                return False
            if n1.val == n2.val:
                return check_subtree(n1,n2) or subtree(n1.left,n2) or subtree(n1.right,n2)
            return subtree(n1.left,n2) or subtree(n1.right,n2)

        return subtree(root,subRoot)