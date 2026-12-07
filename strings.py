#len function in strings
user_name="aditya chukka"
print(len(user_name))

#f which is like concatenation in python
query=f"create DATATABLE where username='{user_name}'"
print(query)

#lower and upper
first_name="Aditya"
last_name="chukka"
print(first_name.lower())
print(last_name.upper())

#title - shows first letter in each word as capital, capitalize - shows only firs word in sentence as capital
updated_name="aditya chukka"
word_desc="learn the sentence properly"
print(updated_name.title())
print(updated_name.capitalize())

# getting the word based on positive index and negative index
print(updated_name[0])
print(updated_name[2])
print(updated_name[-1])
print(updated_name[-2])
#check wih AI once whether this can be done 
updated_name[0]="b"
print(updated_name)

