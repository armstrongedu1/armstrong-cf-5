file = open("file.txt")
n = int(input())

# your code goes here
cont = file.readlines()
print(cont[n-1])

file.close()
