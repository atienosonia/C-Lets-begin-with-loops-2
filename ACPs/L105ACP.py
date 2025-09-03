num = int(input("Enter any number:"))


count = 0

while num != 0:
  count+=1
  num=num//10

print(f"There are {count} digits in the number")