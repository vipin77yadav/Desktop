#print 1-2+3-4+5-6...........n
'''
sum=0
n=int(input("enter no. of term"))
for i in range (1,n+1):
    if i%2==0:
        sum=sum-i
    else:
        sum=sum+i
    print("sum of series is",sum)
    '''
#OR
sum=0
s=1
n=int(input("enter no. of term"))
for i in range (1,n+1):
    sum=sum+s*i
    s=s*-1
print("sum of series is",sum)