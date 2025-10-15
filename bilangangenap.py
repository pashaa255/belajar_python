x = int(input("Masukan nilai awal: "))
y = int(input("masukan nilai akhir: "))
while x <= y :
    if x % 2 ==0:
        print(x)
    x = x + 1
print("===================================================")
print("tabel perkalian")
a = int(input("masukan nilai : "))
b = int(input("masukan nilai :"))

i = a
while i <= b:
    j = a
    while j <=b :
        print(f"{i} x {j} = ", i*j, end="\t")
        j+=1
    print()
    i+=1
