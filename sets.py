#Explanation of sets : duplicates are not allowed in sets. Sets are unordered collection of unique elements. Sets are mutable, we can add or remove elements from the set. Sets are defined by using curly braces {} or by using the set() function.
numbers={1,2,3,4,5,6,7,8,9,10}
print(numbers)

#we cannot access or modify any specific number from set. the below won't work and will throw error
#numbers[0]=11
#print(numbers[0])

#can be accessed only through for loop like below
for num in numbers:
    print(num)

#add method is used to add a single element to the set
numbers.add(11)
print(numbers)

#remove is used to remove the element from the set. If the element is not present in the set, it will throw an error.
numbers.remove(11)
print(numbers)
#numbers.remove(12) #this will throw an error as 12 is not present in the set

# discard method is used to remove the element from the set. If the element is not present in the set, it will not throw an error.
numbers.discard(10)
print(numbers)
numbers.discard(12) #this will not throw an error as 12 is not present in the set

# If you want to remove first check the number is present or not like below
if 9 in numbers:
    numbers.remove(9)
    print("9 is removed from the set")
print(numbers)

#the main use of set is to remove duplicates from the list. Below is an example of how to remove duplicates from the list using set.
numbers_list=[1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6,7,8,9,10]
print(f"Numbers list before removing duplicates: {numbers_list}")
set_numbers=set(numbers_list)
print(f"Numbers set after removing duplicates: {set_numbers}")
numbers_list=list(set_numbers)
print(f"Numbers list after removing duplicates: {numbers_list}")