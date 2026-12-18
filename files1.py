#opening a file in try except block
try:
    file=open("logs.txt","w")
    print("file opened successfully")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    file.close()

# open a file nd write the mobile data present in list
mobile_data=["Samsung","Apple","OnePlus","Vivo","Oppo"]
with open("mobile.txt","w") as file:
    for mobile in mobile_data:
        file.write(mobile + "\n")

#open a file and append some other data without overwriting the existing data
more_mobile_data=["Realme","Nokia","Motorola"]
with open("mobile.txt","a") as file:
    for mobile in more_mobile_data:
        file.write(mobile + "\n")