#!/usr/bin/env python3
"""
atds.py
An ongoing file that we will continually add class definitions
to in order to keep track of and implement data structures.
Currently contains Stack, Queue, and Deque implementations.
"""

__author__ = "Arjun Dhadwal"
__version__ = "02-19-26"

class Stack(object):
    def __init__(self):
        self.list = []

    def push(self, item):
        """
        Adds an item to the end of the stack.
        """
        self.list.append(item)

    def pop(self):
        """
        Removes an item from the end of the stack.
        """
        if len(self.list)>0:
            return self.list.pop()
    
    def peek(self):
        """
        Gets the top item from the stack
        """
        if len(self.list)>0:
            return self.list[-1]
        
    def is_empty(self):
        """
        Returns true if the stack is empty, false otherwise.
        """
        return len(self.list) == 0
    
    def size(self):
        """
        Returns the length of the stack.
        """
        return len(self.list)
    
    def __repr__(self)->str:
        return "Stack"+str(self.list)
    
class Queue(object):
    """
    The Queue class. List datastructure that is FI-FO. The head is stored at index 0.
    """
    def __init__(self):
        self.queue = []

    def enqueue(self,item)->None:
        """
        Adds an item to the queue.
        
        :param item: Item to add to the queue.
        """
        self.queue.append(item)

    def dequeue(self):
        """
        Removes and returns the item at the front of the queue.
        """
        if len(self.queue)>0:
            return self.queue.pop(0)

    def peek(self):
        """
        Returns the first item in the queue.
        """
        if len(self.queue)>0:
            return self.queue[0]
    
    def size(self)->int:
        """
        Returns the size of the queue.
        
        :return: Integer length of the queue
        :rtype: int
        """
        return len(self.queue)
    
    def is_empty(self)->bool:
        """
        Checks whether the array has elements or not
        
        :return: Whether or not the queue is empty
        :rtype: bool
        """
        return len(self.queue) == 0
    
    def __repr__(self)->str:
        return "Queue"+str(self.queue)
    
class Deque(object):
    """
    The Deque, or double-ended queue, class. 
    """
    def __init__(self):
        self.deque = []

    #front is item zero, rear is end of the array

    def add_front(self, item):
        """
        Adds an item to the front of the deque.
        """
        self.deque.insert(0,item)

    def add_rear(self,item):
        """
        Adds an item to the back of the deque.
        """
        self.deque.append(item)

    def remove_front(self):
        """
        Removes and returns the item at the front of the queue.
        """
        if len(self.deque)>0:
            return self.deque.pop(0)
    
    def remove_rear(self):
        """
        Removes and returns the item at the back of the queue.
        """
        if len(self.deque)>0:
            return self.deque.pop()
    
    def size(self):
        """
        Returns the size of the deque.
        """
        return len(self.deque)
    
    def is_empty(self):
        """
        Checks if the deque is empty. Returns True if it is empty.
        """
        return len(self.deque) == 0
    
    def peek_front(self):
        """
        Returns the first item in the queue.
        """
        if len(self.deque)>0:
            return self.deque[0]
        
    def peek_rear(self):
        """
        Returns the last item in the queue.
        """
        if len(self.deque)>0:
            return self.deque[-1]
    
    def __repr__(self)->str:
        return "Deque"+str(self.deque)
    
class Node(object):
    def __init__(self, data):
        self.data = data
        self.next = None
    
    def __repr__(self)->str:
        return str(self.data)
    
    def set_data(self, new_data)->None:
        self.data = new_data
    def get_data(self):
        try:
            return self.data
        except:
            return None ###Safety I have added. Learned it from the testers.
    
    def set_next(self,new_next)->None:
        self.next = new_next
    def get_next(self)->"Node":
        return self.next # type: ignore Seen on google
    
class UnorderedList(object):
    #head: Node ###type hinting???? found on google

    def __init__(self):
        self.head = None

    def __repr__(self) -> str:
        result = "UnorderedList["
        item = self.head
        while item != None:
            result += f"{str(item)}," ##Found this solution on google for f strings.
            item = item.get_next()
        result += "]"
        return result
    
    def add(self, item):
        """
        Inserts an item into the first slot of the unordered list and links it by "shifting" all other items down a position.
        """
        new_node = Node(item)
        #if self.head != None:
        new_node.set_next(self.head)
        self.head = new_node

    def append(self, item):
        """
        Adds an item onto the end of the unordered list and sets the previous item's pointer to the new Node.
        """
        if self.head == None:
            self.head=Node(item)
        current = self.head
        while current != None and current.get_next() != None:
            current = current.get_next()
        new = Node(item)
        current.set_next(new)

    def length(self):
        node_count = 0
        current = self.head
        while current != None:
            node_count+=1
            current = current.get_next()
        return node_count
    
    def search(self, item):
        """
        Returns True if item exists in the list, False if not.
        """
        if self.head == None:
            return None
        current = self.head
        while current != None:
            if current.get_data() == item:
                return True
            current = current.get_next()
        return False
    
    def insert(self, item, index):
        if self.head == None:
            return
        new = Node(item)
        prev = None
        current = self.head
        for i in range(index): ###getting to the desired index....
            prev = current
            current = current.get_next()
        if prev == None: ###Stops vscode from throwing a tantrum
            return
        prev.set_next(new)
        new.set_next(current)

    def index(self, item)->int:
        """
        Gets the index of an item in the list. Returns integer index or -1 if it is not present.
        """
        if self.head == None:
            return -1
        index = 0
        current = self.head
        while current.get_data() != None:
            if current.get_data() == item:
                return index
            index += 1
            current = current.get_next()
        return -1

    def is_empty(self)->bool:
        return self.head == None

    def remove(self, item):
        if self.head == None:
            return
        prev = None
        current = self.head
        while current != None:
            if current.get_data() ==  item:
                if prev == None:
                    self.head = current.get_next()
                else:
                    prev.set_next(current.get_next())
            else:
                prev = current
                current = current.get_next()
        return
    
    def pop(self, n=-1): ### NOT WORKING
        if self.head == None:
            return None
        prev = None
        current = self.head
        if n==-1:
            while current.get_next() != None:
                prev = current
                current = current.get_next()
            if prev != None: ###if length >1 cut the previous link
                prev.set_next(None)
            else: ###or if previous doesnt exist, remove all elements.
                self.head = None
            return current
        elif n==0:
            replacement = current.get_next()
            self.head=replacement
            return current
        else:
            for i in range(n):
                prev = current
                current = current.get_next()
            if current.get_next() != None and prev != None:
                prev.set_next(current.get_next()) ##cutting and stitching link
            elif prev != None:
                prev.set_next(None) ###cutting link
            else:
                self.head = current.get_next()
            return current
        
    def _ULpeek_(self): #Not to be used outside atds
        cur = self.head
        if cur == None:
            return None
        else:
            while cur.get_next() != None:
                cur = cur.get_next()
            return cur.get_data()
        
    def get(self,index):
        cur = self.head
        if cur == None:
            return None
        for i in range(index):
            cur = cur.get_next()
        return cur.get_data()
        
class UnorderedListStack(object):
    def __init__(self) -> None:
        self.ul = UnorderedList()
    
    def __repr__(self):
        return "UnorderedListStack["+str(self.ul)[14:]

    def push(self, item):
        self.ul.add(item)

    def pop(self):
        return self.ul.pop(0)
    
    def peek(self):
        return self.ul.head
    
    def size(self):
        return self.ul.length()
    
    def is_empty(self):
        return self.ul.head == None

class HashTable(object):
    def __init__(self, size:int):
        self.size = size
        self.entries = 0
        self.slots = [None for i in range(size)]
        self.data = [None for i in range(size)]

    def __repr__(self)->str:
        string = "HashTable["
        for i in range(self.size):
            string+=("("+str(self.slots[i])+","+str(self.data[i])+"), ")
        string += "]"
        return string

    def hash_function(self,key):
        return key%self.size
    
    def linear_probe(self, startIndex)->int:
        index = startIndex
        while self.data[index]!=None and self.entries<self.size:
            index=(index+1)%self.size
        return index
    
    def __len__(self):
        return self.entries

    def put(self, key, value)->None:
        hashIndex = self.hash_function(key)
        if self.slots[hashIndex] == key: #Key exists, replacing
            self.data[hashIndex] = value
        else:
            toInsertIndex = self.linear_probe(hashIndex) #Key does not exist.
            self.slots[toInsertIndex] = key 
            self.data[toInsertIndex] = value
            self.entries +=1 #adding an entry.

    def get(self, key):
        if self.slots[self.hash_function(key)] == key:
            return self.data[key%self.size]
        else:
            index = self.hash_function(key)
            while self.data[index]!=None:
                if self.slots[index] == key:
                    return self.data[index]
                index=(index+1)%self.size
            return None
    
    def delete(self,key): #Not required by assignment description on crashwhite.
        if self.slots[self.hash_function(key)] == key:
            data = self.data[self.hash_function(key)]
            self.data[self.hash_function(key)] = None
            self.slots[self.hash_function(key)] = None
            return data
        else:
            index = self.hash_function(key)
            while index<self.size and self.data[index]!=None:
                if self.slots[index] == key:
                    data = self.data[index]
                    self.data[index] = None
                    self.slots[index] = None
                    return data
                index+=1
            return None

class BinaryTree(object):
    def __init__(self, data, left=None, right=None):
        self.left_child = left
        self.right_child = right
        self.data = data

    def get_left_child(self):
        return self.left_child
    
    def get_right_child(self):
        return self.right_child
    
    def get_root_val(self):
        return self.data
    
    def set_root_val(self, data):
        self.data = data
    
    def insert_left(self, data):
        condition = self.left_child!=None
        if condition:
            sub_L = self.left_child
        self.left_child = BinaryTree(data)
        if condition:
            self.left_child.left_child = sub_L # type: ignore

    def insert_right(self,data):
        condition = self.right_child!=None
        if condition:
            sub_R = self.right_child
        self.right_child = BinaryTree(data)
        if condition:
            self.right_child.right_child = sub_R # type: ignore

    def __repr__(self):
        return "BinaryTree[key="+str(self.data)+",left_child="+str(self.left_child)+",right_child="+str(self.right_child)+"]"

class LinearSearcher: #Yash helped with this 1
    def search(self, numbers, target):
        for i, num in enumerate(numbers):
            if num == target:
                return i
        return None

class BinarySearcher: #Shoutout Yash for helping me understand this one too
    def search(self, numbers, target):
        low, high = 0, len(numbers) - 1
        while low <= high:
            middle = (low + high) // 2
            if numbers[middle] == target:
                return middle
            elif numbers[middle] < target:
                low = middle + 1 #search in the zone higher
            else:
                high = middle - 1 #search in the zone lower
        return None

def main():
    uls = UnorderedListStack()
    uls.push("1")
    uls.push("2")
    uls.push("3")
    print(uls)
    print(uls.peek())
    print(uls.pop())
    print(uls)
    print(uls.size())
    print(uls.is_empty())
    uls.pop()
    uls.pop()
    print(uls)
    print(uls.is_empty())



if __name__ == "__main__":
    main()