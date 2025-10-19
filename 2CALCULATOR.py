#calculater with loop:
#correct Answer:
firstNumber= float(input ("please enter the first number:  "))
secandNumber=float(input ("please enter the scound number:  "))
operator= input("please enter the operator or q to stop:  ")



while operator!="q":
    
    if operator== "-":
        print(firstNumber - secandNumber)
    elif operator== "+":
        print(firstNumber + secandNumber)
    elif operator== "*":
        print(firstNumber * secandNumber)
    elif operator== "/":
         print(firstNumber / secandNumber)
         
    firstNumber= float(input ("please enter the first number:  "))
    secandNumber=float(input ("please enter the scound number:  "))
    operator= input("please enter the operator or q to stop:  ")


    