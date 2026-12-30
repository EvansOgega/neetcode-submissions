# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        
        def pathSum(root, target):
            if not root:
                return False

            if not root.left and not root.right and target - root.val == 0:
                return True

            if pathSum(root.left, target - root.val):
                return True
            if pathSum(root.right, target - root.val):
                return True
            
            return False
        
        return pathSum(root, targetSum)