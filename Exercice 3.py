n=int(input("Somme des pairs jusqu'à N: "))
somme=0
for i in range(1, n+1):
    if i in range(1, n+1):
        if i % 2==0:
            somme+=1
print(f"Somme : {somme}")
print (f"Somme : {somme}")
