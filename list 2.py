l=[2,4,6,8,10,18]
n=int(input("enter a number"))
found=False
for i in range(len(l)):
    if l[i]==n:
        found=True
        break
    if found:
        print(n,"is found at index",i)
    else:
        print(n,"is not found in the list")