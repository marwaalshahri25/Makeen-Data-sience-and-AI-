#Q1: Solution without Isdigit
Positive=[]
Negative=[]

while True:
    num=input("Enter a Number  or q to stop:")
    if num == 'q':
        break
    else:
        num=int(num)
        if num>=0:
           Positive.append(num )
      
        else:
            Negative.append(num)


print(Positive,Negative)



#Solution with Isdigit" ??
Positive=[]
Negative=[]

while True:
    num=input("Enter a Number  or q to stop:")
    if num == 'q':
        break
   
        if num.isdigit():
            num=int(num)
           Positive.append(num )
      
       elif num[0]=='-'
            num=int(num [1:])*-1
            Negative.append(num)


print(Positive,Negative)


#Q2:

numbers=[]
while True:
    num=input("enter number or done:")
    if num=="done":
     break
    elif num.isdigit():
      numbers.append(int(num))
      
    elif num[0]=="-":
      num=int(num[1:])*-1 
      numbers.append(num)
     
print(sum(numbers))  

        
        



