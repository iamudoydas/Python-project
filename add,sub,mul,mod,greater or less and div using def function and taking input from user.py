#add,sub,mul,mod,greater or less and div using def function and taking input from user

def calculation(a,b):
    print("add:",a+b)
    print("sub:",a-b)
    print("mul:",a*b)
    print("div:",a/b)
    print("mod:",a%b)
    if a>b:
        print("A is greater than B")
    else:
        print("B is greater than A")

print("-----:Input:-----")
x=float(input("enter first number(A):"))
y=float(input("enter second number(B):"))
print("-----:Calculation:-----")

calculation(x,y)

print("----THANK YOU FOR USING FUNCTION-----")
