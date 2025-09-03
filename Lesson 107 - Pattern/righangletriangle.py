print("half Pyramid Pattern of Stars (*) : ")
n = int(input("Enter the number of rows: "))

# outer loop to handle the number of rows
for i in range(n):
    for j in range(i+1):
        print("* ", end="")
    print()