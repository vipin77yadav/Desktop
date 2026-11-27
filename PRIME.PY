num=int(input("enter a number"))
p=0
for i in range(2,num):
    if num%i==0:
        p=p+1
if p>0:
    print("prime")
else:
    print("not prime")
