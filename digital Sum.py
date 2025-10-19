#"""
n=12345
total =0
while n>0:
    digital= n%10
    total=total+digital
    n=n//10
    print(total)
 #"""   

#another solve :

number=input("Enter a Number :")
total = 0
counter=0
while counter <len(number):
     
    total =total +int(number[counter])
    counter =counter +1 
print (total)



5