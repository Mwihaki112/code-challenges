# Code wars
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        placeholder = ListNode(0)
        current = placeholder

        while list1 and list2:
            if list1.val < list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next
            
        current.next = list1 if list1 else list2
        return placeholder.next

def print_list(node):
    while node:
        print(node.val, end="-> ")
        node = node.next
        
    print("None")

if __name__ == "__main__":
    a = ListNode(1, ListNode(2, ListNode(4)))
    b = ListNode(1, ListNode(3, ListNode(4)))

    sol = Solution()
    result = sol.mergeTwoLists(a, b)
    
    print_list(result)        