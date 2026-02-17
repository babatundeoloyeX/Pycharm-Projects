data = [23, 54, 2, 7, 33, 100, 14]
# Run following commands on list data in PyCharm console. Observe the outcome.
# print(data[0], data[3], data.sort(), len(data))
# data.pop(4) # this 33 which is 4th element in the list.
# print(data)
# data.append(28) # it adds 28 to the element in the list.
# print(data)
# print(data + data) # adds up all elements in the list.
#########################################################################################
"""
# Built-in functions: min(list) returns the smallest element in the list, 
max(list) returns the largest element in the the list, 
sum(list) returns the sum of all elements in the list, 
sorted(list) returns a new sorted list (original list remains unchanged)
"""
# Given the list of marks from a test, find the class average:
marks = [99, 34, 55, 23, 55, 66]
avg = sum(marks)/len(marks)
print(avg)
###########################################################################################
