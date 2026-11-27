'''
for i in range (1,10000):
    temp=i
    digits=len(str(i))
    total=0
    for i in range(digits):
        digit=temp%10
        total+=digit*digits
        temp//=10
        if total==i:
            print(i, end=" ")
'''

for n in range(1,10000):
    sum=0
    temp=n
    l=len(str(n))
    while temp>0:
        a=temp%10
        sum+=a**l
        temp=temp//10
    if  sum==n:
            print(n, end=" ")





