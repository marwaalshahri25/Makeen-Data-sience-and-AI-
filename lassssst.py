frinds=["harry", "Marwa","Noor","Noof"]
if "Marwa" in frinds:
    n=frinds.index("Marwa")
    print(n)
frinds.pop(2) #هنا اذا اريد احف الاسم اللي في موقع 2 اما اذا كان تلقوس  فاضي وهو دايركتلي يحذف اخر عنصر 
print(frinds)


##############################
oldfrinds=["harry", "Marwa","Noor","Noof"]
newfrinds=["Manal","Arwa"]
allfrinds=oldfrinds+newfrinds #هنا لو اريد اجمع قائمتين مع بعض 
print(allfrinds)

################################
#لو حاه اكرر عنصر لعدد معين 
lis=[1,2,3]
newlis=lis*100
print(newlis)
##################################
#max and mun and sum :
lis=[1,2,3]
print(max(lis))

lis=[1,2,3]
print(sum(lis))

lis=[1,2,3]
print(min(lis))