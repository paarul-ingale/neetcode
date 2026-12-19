class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        
        def tree(left , right):
            if left > right:
                return None
 
            middle = (left + right) // 2

            node = TreeNode(nums[middle])
            
            
        
            node.left = tree(left, middle - 1)
            node.right = tree(middle + 1, right)
            return node

        return tree(0 , len(nums)-1)        