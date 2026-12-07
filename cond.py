#if condition , loggedin check
isLoggedIn=True
if isLoggedIn==True:
    print("User is logged in")

if isLoggedIn==False:
    print("Login/SignUp to continue")

#following --->unfollow option
#not following --->follow option
isFollowing=False

if isFollowing==True:
    print("Unfollow")

if isFollowing==False:
    print("Follow")

#implmenetation of if else condition for the above

if isFollowing==True:
    print("Unfollow")
    print("You are following this user")
else:
    print("Follow")


#Use of multiple if else conditions
day="sample"
if day=="Sunday":
    print(f"Today is {day}:1")
elif day=="Monday":
    print(f"Today is {day}:2")
elif day=="Tuesday":
    print(f"Today is {day}:3")
elif day=="Wednesday":
    print(f"Today is {day}:4")
elif day=="Thursday":
    print(f"Today is {day}:5")
elif day=="Friday":
    print(f"Today is {day}:6")
elif day=="Saturday":
    print(f"Today is {day}:7")
else:
    print("Invalid day")