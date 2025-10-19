number=input("Enter the number:")
m=int(number)

while number != "":
    number=input("Enter the number:")
    if number !="":
       if int(number)<m:
           m=int(number)
print("The Largest No is ",m)