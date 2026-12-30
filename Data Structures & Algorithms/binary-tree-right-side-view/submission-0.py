# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        result = []

        def bfs(node):
            nonlocal result
            queue = deque()

            if not node:
                return
            
            queue.append(node)

            while len(queue) > 0:
                length = len(queue)
                for i in range(length):
                    curr = queue.popleft()

                    if i == length - 1:
                        result.append(curr.val)
                    
                    if curr.left:
                        queue.append(curr.left)
                    
                    if curr.right:
                        queue.append(curr.right)
        bfs(root)
        return result