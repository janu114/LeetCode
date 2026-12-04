# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        if not head:
            return None

        # Step 1: Create the "Vine" (Backbone)
        # We transform the linked list into a right-leaning tree
        dummy = TreeNode(0)
        current_tree = dummy
        n = 0
        
        curr = head
        while curr:
            current_tree.right = TreeNode(curr.val)
            current_tree = current_tree.right
            curr = curr.next
            n += 1

        # Step 2: The DSW Compression
        # We calculate how many nodes are in the "perfect" bottom row
        import math
        h = int(math.log2(n + 1))
        m = 2**h - 1
        
        # Initial pass to handle the 'extra' nodes
        self.compress(dummy, n - m)
        
        # Successive passes to balance the rest
        while m > 1:
            m //= 2
            self.compress(dummy, m)
            
        return dummy.right        

    def compress(self, root, count):
        """Perform 'count' left rotations to move nodes up the tree."""
        scanner = root
        for _ in range(count):
            child = scanner.right
            # Standard Left Rotation logic
            scanner.right = child.right
            scanner = scanner.right
            child.right = scanner.left
            scanner.left = child    
        