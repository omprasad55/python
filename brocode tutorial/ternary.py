num = -5
print("Positive" if num > 0 else "Negative")

print("Even" if num%2==0 else "Odd")

a= int(input("Enter A:"))
b= int(input("Enter B:"))
c= int(input("Enter C:"))

largest = "A" if (a>b and a>c) else ("B" if (b>a and b>c) else "C") 

print(f"largest between a, b and c is {largest}")