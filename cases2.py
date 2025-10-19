 #if condtition :
floor = input("Enter the floor number: ")
floor = int(floor)

if floor>13:
    actualFloor = floor -1
    print(" The actual floor is :" ,actualFloor)
elif floor == 13:
   print("invalid input")
else:
    actualFloor = floor
print(" The actual floor is :" ,actualFloor)