l1=input("enter colors in list 1:").split()
l2=input("enter colors in list 2:").split()
print([x for x in l1 if x not in l2])
