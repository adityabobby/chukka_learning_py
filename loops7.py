#explanation of continue using for loop - usually continue is used to skip the current iteration of the loop and move to the next iteration. In this example, we will use continue to skip printing the title "nokia" from the list of titles.  
status=['paid','unpaid','paid','unpaid','paid']
for stat in status:
    print(f"Account is {stat}")
    if stat=='unpaid':
        continue
    print(f"Account is {stat} and it is paid")
    print("This account is valid and can be used for further processing")
    print("---------------------------------------------------")