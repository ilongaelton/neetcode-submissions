class Solution:
    def isSubtree(
        self,
        root: Optional[TreeNode],
        subRoot: Optional[TreeNode]
    ) -> bool:

        # An empty tree is a subtree of any tree
        if subRoot is None:
            return True

        # A non-empty subtree cannot exist in an empty tree
        if root is None:
            return False

        # Check whether the trees match starting at this node
        if self.sameTree(root, subRoot):
            return True

        # Otherwise, search in the left or right subtree of root
        return (
            self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )

    def sameTree(self, s: Optional[TreeNode], t: Optional[TreeNode]) -> bool:
        # Both trees ended at the same time
        if s is None and t is None:
            return True

        # One ended before the other, or values differ
        if s is None or t is None or s.val != t.val:
            return False

        # Both values match, so compare both children
        return (
            self.sameTree(s.left, t.left)
            and self.sameTree(s.right, t.right)
        )
        