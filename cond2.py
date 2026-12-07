#Use of match which is same as switch case in other programming languages
user_role="Hacker"

match user_role:
    case "Admin":
        print("Welcome to dashboard")
    case "Student":
        print("Find the courses")  
    case "Tutor":
        print("Find the messages from students")
    case _:
        print("You are not allowed to access this page") 

#Another example of match case
day=8
match day:
    case 1:
        print("Today is Sunday")
    case 2:
        print("Today is Monday")
    case 3:
        print("Today is Tuesday")
    case 4:
        print("Today is Wednesday")
    case 5:
        print("Today is Thursday")
    case 6:
        print("Today is Friday")
    case _:
        print("Today is Saturday")
    