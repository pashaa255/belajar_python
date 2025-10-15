x = int(input("mulai= "))
y = int(input ("sampai="))

print("x\t|x+2|\tx*x \t(x+2)*x^2")
print("------------------------------------------------------------")

while x <= y :
    a = x + 2
    b = x * x
    c = (x+2)*x**2

    print("|%d\t| %d\t| %d\t| %d\t|"%(x, a, b, c))

    x = x + 1
