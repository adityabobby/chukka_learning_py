#to check if the file exists or not
import os

if os.path.exists("mobile.txt")==False:
    print("File does not exist")
    file=open("mobile.txt","w")
    file.close()
else:
    print("File exists")

#to check if file exists then remove it
if os.path.exists("mobile.txt"):
    os.remove("mobile.txt")
    print("File removed successfully")