#List[] ordered and changeable. Duplicates OK


fruits = ["apple","peach","mango","banana"]

fruits[0] = "pineapple"

fruits.append("apple")

print(fruits)

#print (len(fruits))

#fruits.sort()

#fruits.reverse()

# fruits.clear()

print(fruits.index("apple"))

for i in fruits:
    print(i)
