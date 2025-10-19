numbers = []
newNo = 0

while True:
    newNo = input("Enter the number or 'q' to quit : ")
    if newNo == "q":
        break
    if newNo.isdigit():
        newNo = int(newNo)
        numbers.append(newNo)
    else:
        numbers.append(newNo)
print(("The list of numbers is : ", numbers))



############################################
# if we want to add element in spesific place:(.insert)
newlist=["Ali", 3, "noor"]
newlist.insert(2,"4")
print(newlist)
#################################################
#if i want to i
frinds=["harry", "Marwa","Noor","Noof"] 
if "Marwa" in frinds:
    n=frinds.index("Marwa")
    print(n)
##########################################
    