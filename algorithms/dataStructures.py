#!/usr/bin/env python

''' 
	0. Initialize Node
	1. Single Linked Lists 
	1.1 Insert
		1.1.1 Insert at the beginning
		1.1.2 Insert at specific index
		1.1.3 Insert at the end 
	1.2 Update Linked List
	1.3 Searching the linked list for specific value
	1.3 Delete Linked List
	1.4 Traverse A linked List(print data of linked list)
	
	2. Double Linked List
	3. Circular Linked List
	4. Double Circular Linked List
		
'''

# Create a Node Class

class Node(object):
	def __init__(self, data=None):
		self.data = data
		self.next = None
		
	def setData(self, data):
		self.data = data
		
	def getData(self):
		return self.data
		
	def setDNext(self, next):
		self.next = next
		
	def getNext(self):
		return self.next
		
# Create Linked List which have differet kind of method
'''
	Basic Operation of Linked List
		Creation
		Traversing
		Insertion (bignning, between, end)
		Deletion - remove
		Search
		Sort
		size
		Concatenation
'''
class sLinkedList(object):
    def __init__(self):
	    self.head = None
		
    def printList(self):
        val = self.head
        while val is not None:
            print(val.data, end=" -> ")
            val = val.next

    def insertAtBeginning(self, data):
	    newNode = Node(data)
	    newNode.next = self.head
	    self.head = newNode
		
    def insertBetween(self, preNode, data):
	    if preNode.next is None:
		    print("The previous node is absent")
		    return
	    else:
		    newNode = Node(data)
		    newNode = Node(data)
		    newNode.next = preNode.next
		    preNode.next = newNode
			
    def insertAtEnd(self, data):
	    newNode = Node(data)
	    if self.head is None:
		    self.head = newNode
		    return
	    last = self.head
	    while last.next:
		    last = last.next
	    last.next = newNode

    def removeNode(self, removekey):
        val = self.head
        print("_________________")    
        if val is not None:
    	    if val.data == removekey:
    		    self.head = val.next
    		    val = None
        while val is not None:
    	    if val.data == removekey:
    		    break
    	    prev = val
    	    val = val.next
        if val == None:
    	    return
        prev.next = val.next
        val = None

    def search(self, value):
	    cur = self.head 
	    pos = 0
	    while cur:
		    if cur.data == value:
			    return f"Value '{value}' found at position {pos}"
		    cur = cur.next
		    pos += 1
	    return f"Value '{value}' not found in the lisked list"	
	
def LinkedListApp():
    days = sLinkedList()
    days.head = Node("Mon")

    elm2 = Node("Tue")
    elm3 = Node("Wen")
    elm4 = Node("Thr")
    elm5 = Node("Fir")		
    elm6 = Node("Sat")
    elm7 = Node("Sun")	
    days.head.next = elm2
    elm2.next = elm3
    elm3.next = elm4
    elm4.next = elm5
    elm5.next = elm6
    elm6.next = elm7
    days.insertAtBeginning(2000)
    days.insertAtBeginning(2001)
    days.insertAtBeginning(2002)
    days.insertAtBeginning(2003)
    days.insertAtEnd(1900)
    days.insertAtEnd(1901)
    days.insertBetween(days.head.next.next, "10000000000")
    days.insertBetween(elm6.next, "20000000000")
    days.insertBetween(elm7.next, "30000000000")
    days.insertBetween(elm7.next.next, "40000000000")
    days.insertBetween(elm7.next.next.next.next.next, "50000000000")
    print(days.search("Tue"))
    print(days.search("Thr"))
    print(days.search("Friday"))

    days.removeNode("sun")

    days.printList()
    print()


class dNode(object):
	def __init__(self, data=None):
	    self.data = data
	    self.prev = None
	    self.next = None

class dLinkedList(object):
	def __init__(self):
	    self.head = None
	    self.tail = None
    
	def forwardTraversal(self):
		val = self.head
		while val is not None:
			print(val.data, end=" -> ")
			val = val.next
	def backwardTraversal(self):
		val = self.tail
		while val is not None:
			print(val.data, end = " -> ")
			val = val.prev

def dLinkedListApp():
    dData = dLinkedList()
    dData.head = dNode(3)
    dData.tail = dNode(9)
    elm1 = dNode(4)
    elm2 = dNode(5)
    elm3 = dNode(6)
    elm4 = dNode(7)
    elm5 = dNode(8)
    elm6 = dNode(9)

    dData.head.next = elm1
    elm1.next = elm2
    elm2.next = elm3
    elm3.next = elm4
    elm4.next = elm5
    elm5.next = elm6
    dData.tail.prev = elm5
    #elm6.prev = elm5
    elm5.prev = elm4
    elm4.prev = elm3
    elm3.prev = elm2
    elm2.prev = elm1
	
    dData.forwardTraversal()
    print()
    dData.backwardTraversal()
    print()

def main():
    LinkedListApp()
    dLinkedListApp()


if __name__ == "__main__":
    main()
