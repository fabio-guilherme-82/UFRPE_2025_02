print("Digite a nota da 1VA")
n1 = float(input())

print("Digite a nota da 2VA")
n2 = float(input())

#print("A média é", (n1+n2)/2)

media = float((n1+n2)/2)

if(n3<7):
    print ("Digite a nota da 3VA")
    n4 = float(input())
    if (n4>n1):
        media = (n4+n2)/2
print("A média é", media)