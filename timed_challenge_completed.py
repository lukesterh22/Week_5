'''
3. Remove Duplicates (Keep Order)
Return the values in the order they first appeared, without duplicates.
Input: ["apple", "banana", "apple", "kiwi", "banana"]
Output: ["apple", "banana", "kiwi"]
'''
lst = ["apple", "banana", "apple", "kiwi", "banana"]
def remove_duplicates(items):
    sett = set()
    output = []
    for item in items:
        if item not in sett:
            sett.add(item)
            output.append(item)
    return output


unique_fruits = remove_duplicates(lst)
print(unique_fruits) 
#Output: ['apple', 'banana', 'kiwi'] 

#Timer:17:45

#Explanation:
'''I chose the problem above because it involves using a set to track seen items while maintaining the order of first appearances.
In the practice problem set I just completed, I used sets to remove duplicates from lists.
In the return_duplicates function I chose to use a combination of 
a set and a list. The set was used to track which fruits have already been 
seen in the list, while the list kept the original order of the fruits.
The structure was ideal becasue sets offer constatnt look up which makes it 
efficient when you have to clear out duplicates. The time limit of 30 minutes influenced 
the way I approached the problem. I focused on a simple and efficient solution
I was able to break down the problem into small steps which allowed me to piece it together at the end
and complete it within the time limit. One trade off I made was not labeling variables more descriptively
to save time. I also opted for a straightforward approach rather than exploring other ways to solve the problem.
I look foward to doing more timed challenges as it puts pressure on me to think quickly and
improves my problem solving skills.
'''