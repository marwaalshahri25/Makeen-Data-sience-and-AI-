
def fictorial(n):
    result=1
    if n==0:
       return 1
    while n>=1:
        result = result * n
        n=n-1
    return result
print(fictorial(4))

###########################
"""
def fictorial(n):
    result = 1
    for i in range (1,n+1):
       result *= i
    return result

num=int(input("Enter a Number :"))
print("Factoroial :",fictorial(num))
 """       