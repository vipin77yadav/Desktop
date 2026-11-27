#write a program to check and print the statement that aperson is teenager,adult, seniorcitizen, superseniorcitizen

'''age=int(input("enter your age"))
if age<13:
    print("child")
elif age<=19:
    print("teenager")
elif age<=59:
    print("adult")
elif age<=79:
    print("seniorcitizen")
else:
    print("super seniorcitizen")
      
'''

def find_max_min(a,b):
    if a>b:
        print("maximum",a)
    else:
        print("maximum",b)

num1=int(input("enter your 1 no:-"))
num2=int(input("enter your 2 no:-"))
find_max_min(num1,num2)