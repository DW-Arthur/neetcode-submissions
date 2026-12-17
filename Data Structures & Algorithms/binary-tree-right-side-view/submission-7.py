# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # BFS
        result = []
        q = collections.deque()
        q.append(root)
        # Add the last node of each level
        while len(q)>0:
            currentLen = len(q)
            currentlevel = []
            add = None
            for i in range(currentLen):
                node = q.popleft()
                print('test')
                if node is not None:
                    print('test2')
                    currentlevel.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
                    add = node.val
            if add is not None:
                result.append(add)
        return result
