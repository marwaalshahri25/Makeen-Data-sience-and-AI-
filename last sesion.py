#When we want to add a nwe element in list  we ues (.append())

numbers =[]
newNo=0
while True:
    newNo=input("You must enter a new unmber or q to stop :")
    if newNo=="q":
        break 
    numbers.append(int(newNo))
print("The list of Number is :",numbers )