"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        '''
        copies = {None :None}
        temp = head

        #first pass get all nodes 
        while temp:
            copies [temp] = Node(temp.val)
            temp = temp.next 
        
        temp = head

        while temp:
            copies[temp].next = copies[temp.next]
            copies[temp].random = copies[temp.random]
            temp = temp.next  

        return copies[head]
'''
        

        

        if not head:
            return None

        # Insert copies between original nodes
        temp = head
        while temp:
            copy = Node(temp.val)
            copy.next = temp.next
            temp.next = copy
            temp = copy.next

        # Assign random pointers
        temp = head
        while temp:
            if temp.random:
                temp.next.random = temp.random.next
            temp = temp.next.next

        # Separate the two lists
        temp = head
        copyhead = head.next

        while temp:
            copy = temp.next
            temp.next = copy.next

            if temp.next:
                copy.next = temp.next.next

            temp = temp.next

        return copyhead
        