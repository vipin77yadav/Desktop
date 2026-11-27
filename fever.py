temp=float(input("enter your body tempature"))
if temp <98:
    print("normal body tempature")
elif temp<=99.5:
    print("mild fever")
elif temp<=102:
    print("fever")
elif temp<=104:
    print("high fever")
else:
    print("very high fever")
