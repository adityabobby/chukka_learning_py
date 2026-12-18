#to read the data all at once from the file and print it on the console
with open("mobile.txt","r") as file:
    content=file.read()
    print(content)
    file.close()

#to read all the data line by line and place in another list and print it on the console
with open("mobile.txt","r") as file:
    lines=file.readlines()
    mobile_list=[]
    for line in lines:
        mobile_list.append(line.strip())
    print(mobile_list)
    file.close()



