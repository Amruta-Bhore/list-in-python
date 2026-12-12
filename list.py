#list :-
#1. Lists are used to store multiple items in a single variable.
#2. Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, 
#   and Dictionary, all with different qualities and usage.
#3. Lists are created using square brackets:

a = ["mango", "banana", "apple"]
print(a)

#List items are ordered, changeable, and allow duplicate values.
#List items are indexed, the first item has index [0], the second item has index [1] etc.

##1.Changeable
#The list is changeable, meaning that we can change, add, and remove items in a list after it has been created.

##Allow Duplicates
#lists are indexed, lists can have items with the same value:

b = ["mango", "banana", "apple","banana","apple"]
print(b)

##List Length
#To determine how many items a list has, use the len() function:

b = ["mango", "banana", "apple","banana","apple"]
print(len(b))

#A list can contain different data types:

#List Items - Data Types
#List items can be of any data type:
#A list can contain different data types:

x = ["abc", 34, True, 40, "male"]
print(x)

##type()

#From Python's perspective, lists are defined as objects with the data type 'list':

mylist = ["apple", "banana", "cherry"]
print(type(mylist))

##The list() Constructor
#It is also possible to use the list() constructor when creating a new list.

thislist = list(("apple", "banana", "cherry"))        # note the double round-brackets
print(thislist)

#Access Items
#List items are indexed and you can access them by referring to the index number:

thislist = ["apple", "banana", "cherry"]
print(thislist[1])          #ans:= apple

#Negative Indexing
#Negative indexing means start from the end
#-1 refers to the last item, -2 refers to the second last item etc.

thislist = ["apple", "banana", "cherry"]
print(thislist[-1])           #ans:= cherry

#Range of Indexes
#You can specify a range of indexes by specifying where to start and where to end the range.
#When specifying a range, the return value will be a new list with the specified items.

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])                                   #ans:= ["cherry", "orange", "kiwi"]

#By leaving out the start value, the range will start at the first item:

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[:4])                                     #ans:= ["apple", "banana", "cherry", "orange"]

#By leaving out the end value, the range will go on to the end of the list:

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:])                                     #ans:= ["cherry", "orange", "kiwi", "melon", "mango"]

#Range of Negative Indexes
#Specify negative indexes if you want to start the search from the end of the list:

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])                                   #ans:= ["orange","kiwi","melon"]
#Check if Item Exists
#To determine if a specified item is present in a list use the in keyword:

thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")
  

#Change Item Value
#To change the value of a specific item, refer to the index number:

thislist = ["apple", "banana", "cherry"]                     # ans:= ['apple', 'blackcurrant', 'cherry']
thislist[1] = "blackcurrant"
print(thislist)

#Change a Range of Item Values
# To change the value of items within a specific range, define a list with the new values,
#  and refer to the range of index numbers where you want to insert the new values:

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]      
thislist[1:3] = ["blackcurrant", "watermelon"]           #ans:= ['apple', 'blackcurrant', 'watermelon', 'orange', 'kiwi', 'mango']
print(thislist)

#Insert Items
#To insert a new list item, without replacing any of the existing values, we can use the insert() method.
#The insert() method inserts an item at the specified index:

thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)                 #ans:= ['apple', 'banana', 'watermelon', 'cherry']

#Append Items
#To add an item to the end of the list, use the append() method:

thislist = ["apple", "banana", "cherry"]
thislist.append("orange")               #ans:= ['apple','banana','cherry','orange']
print(thislist)

#Insert Items
#To insert a list item at a specified index, use the insert() method.
#The insert() method inserts an item at the specified index:

thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")            #ans:= ['apple','orange','banana','cherry']
print(thislist)

#Remove Specified Item
#The remove() method removes the specified item.

t = ["apple", "banana", "cherry"]
t.remove("banana")                     #ans:= ['apple','cherry']
print(t)

#If there are more than one item with the specified value, the remove() method removes the first occurrence:

k = ["apple", "banana", "cherry", "banana", "kiwi"]
k.remove("banana")              #ans:= ['apple','cherry','banana',kiwi']
print(k)

#Remove Specified Index
#The pop() method removes the specified index.

p = ["apple", "banana", "cherry"]
p.pop(1)                        #ans:= ['apple','cherry']
print(p)

#If you do not specify the index, the pop() method removes the last item.

s = ["apple", "banana", "cherry"]
s.pop()                          #ans:= ['apple','banana']
print(s)

#The del keyword also removes the specified index:

o = ["apple", "banana", "cherry"]
del o[0]                        #ans:= ['banana','cherry']
print(o)

#The del keyword can also delete the list completely.

m = ["apple", "banana", "cherry"]
del m

#Clear the List:
#The clear() method empties the list.
#The list still remains, but it has no content.

q = ["apple", "banana", "cherry"]
q.clear()                       #ans:= []
print(q)

