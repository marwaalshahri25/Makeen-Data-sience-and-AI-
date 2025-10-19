# calculate
total=0.0
inputstr =input ("Enter the nuber:")
while inputstr != "":#when the user clike enter without enter any NO. it will show the total 
    value= float(inputstr)
    total=total+value
    inputstr =input ("Enter the nuber:")
print("The total is :",total)
