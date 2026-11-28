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
        

        
        copies = {None: None}

        def copy(node):
            if node in copies:
                return copies[node]

            copies[node] = Node(node.val)
            copies[node].next = copy(node.next)
            copies[node].random = copy(node.random)

            return copies[node]

        return copy(head) 
        