user_roles=("ADMIN","STUDENT","TUTOR")
print(user_roles[0])
print(user_roles[1])
print(user_roles[2])

#tuples values are immutable, we cannot change the values of the tuples once they are created. The below code will give an error.
user_roles[0]="TEACHER" #this is not allowed and will give an error.