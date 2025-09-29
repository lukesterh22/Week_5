"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""
Test1= [10, 20, 30, 20, 40]
Test2= [1, 2, 3, 4, 5]

def has_duplicates(product_ids):
    # Your implementation here
    sett = set()
    for num in product_ids:
        if num in sett:
            return True
        sett.add(num)
    return False

#print(has_duplicates(Test1))
#Output: True
#print(has_duplicates(Test2))
#output: False

#Explanation:
'''The function has_duplicates uses a set to track seen product IDs. 
As it iterates through the list it checks if a number is already in the list.
If it is, it means a duplicate is found and the function stops there and returns true. 
If it finishes the loop without finding duplicates it returns false.
Runtime: O(n) where n is the number of product IDs.
'''



"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class TaskQueue:
    def __init__(self):
        # Your initialization here
        self.head = None

    def add_task(self, task):
        new_node = Node(task)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node


    def remove_oldest_task(self):
        if not self.head:
            return None
        removed_task = self.head.value
        self.head = self.head.next
        return removed_task

#task_queue = TaskQueue()
#task_queue.add_task("Email follow-up")
#task_queue.add_task("Code review")
#print(task_queue.remove_oldest_task())  
#Output: "Email follow-up"

#Explanation:
'''The TaskQueue class uses a linked list to maintain the task order. 
I refered back to the waitlist we created a couple of weeks ago.
Linked lists are great for a queue becuase it allows for 
efficient additction and removals at the beginning and end
of the list without going through it all.
The add_task method appends a new task to the end of the list,
while remove_oldest_task removes and returns the task at the front.
Runtime`: O(1) for both operations.
'''


"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:

    def __init__(self):
        self.seen = set()  

    def add_value(self, value):
        self.seen.add(value)  

    def get_unique_count(self):
        return len(self.seen)

#tracker = UniqueTracker()
#tracker.add(10)
#tracker.add(20)
#tracker.add(10)
#print(tracker.get_unique_count())  
# Output: 2

#Explanation:
'''The Class is a set that is used to store unique values from a stream of numebers.
Sets are great for this problem becasue it automatically handles duplicates.
The add_value method adds a number to the set, and get_unique_count returns the size of the set.
return len(self.seen) counts the number of unique values added so far.
Runtime: O(1) for both operations.
'''