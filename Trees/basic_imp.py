class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val=val
        self.left=left
        self.right = right

class BinaryTree:
    def __init__(self, root_val):
        self.root = TreeNode(root_val)
        
    def insert_left(self, parent, val):
        parent.left = TreeNode(val)
        return parent.left
    
    def insert_right(self, parent, val):
        parent.right = TreeNode(val)
        return parent.right
    
tree = BinaryTree(1)
node2 = tree.insert_left(tree.root, 2)
node3 = tree.insert_right(tree.root, 3)