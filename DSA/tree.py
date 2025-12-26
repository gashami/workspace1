
class Node(object):
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def setLeft(self, node):
        self.left = node
    def setRight(self, node):
        self.right = node
    def getLeft(self):
        return self.left
    def getRight(self):
        return self.right
    def setData(self, data):
        self.data = data
    def getData(self):
        return self.data

class travesalTree():
    def __init__(self):
        self.tree = None
    def inorder(self, tree):
        if self.tree:
            print(tree.getData(), end=' ')
            inorder(tree.getLeft())
            inorder(tree.getRight())
        return 
def inorder(Tree):
        if Tree:            
            inorder(Tree.getLeft())
            print(Tree.getData(), end=' ')
            inorder(Tree.getRight())
        return
def preorder(Tree):
        if Tree:
            print(Tree.getData(), end=' ')
            preorder(Tree.getLeft())
            preorder(Tree.getRight())
        return
def postorder(Tree):
        if Tree:            
            postorder(Tree.getLeft())
            postorder(Tree.getRight())
            print(Tree.getData(), end=' ')
        return
        
def creatTree():
    root = Node(1)
    root.setLeft(Node(2))
    root.setRight(Node(3))
    root.left.setLeft(Node(4))
    root.left.setRight(Node(5))
    root.right.setLeft(Node(6))
    root.right.setRight(Node(7))
    
    print(root.getData())
    print(root.left.getData())
    print(root.right.getData())
    print(root.left.left.getData())
    print(root.left.right.getData())
    t = travesalTree()
    t.inorder(root)
    print('Inorder  Traversal:')
    inorder(root)
    print('\nPreorder  Traversal:')
    preorder(root)
    print('\nPostorder  Traversal:')
    postorder(root)

if __name__ == '__main__':
    creatTree()