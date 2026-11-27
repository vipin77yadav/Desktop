#WAP to insert 25 before 30 in the list
'''L=[10,5,30,40,21]
for i in range (len(L)):
    if L[i]==30:
        L.insert(i,25)
        break
print(L)
'''

#WAP to input number one by one and insert each number at correct position so that the list always remain sorted
L=[ ]
for i in range (5):
    n=int(input("enter a numbr"))
    pos=0
    while pos<len(L) and n>L[pos]:
        pos+=1
    L.insert(pos,n)
print(L)