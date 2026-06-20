class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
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

# Level 1
node2 = tree.insert_left(tree.root, 2)
node3 = tree.insert_right(tree.root, 3)

# Level 2
node4 = tree.insert_left(node2, 4)
node5 = tree.insert_right(node2, 5)

node6 = tree.insert_left(node3, 6)
node7 = tree.insert_right(node3, 7)


# all traversals
root = tree.root

# we have to append node in stack with num, not value, so that we can access left right and val

preorder=[]
inorder=[]
postorder=[]
stack=[(root,1)]

while stack:
    node,num = stack.pop()
    
    if num == 1:
        preorder.append(node.val)
        stack.append((node,2))
        if node.left:
            stack.append((node.left,1))
            
    elif num == 2:
        inorder.append(node.val)
        stack.append((node,3))
        if node.right:
            stack.append((node.right,1))
    
    else:
        postorder.append(node.val)
        
print("Preorder: ", preorder)
print("\n\n")
print("Inorder: ", inorder)
print("\n\n")
print("Postorder: ", postorder)
print("\n\n")
        


