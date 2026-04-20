rows = 3
stars = rows * 2 - 1

for i in range(rows):
    print("  " * (rows - i - 1) + "* " * (2*i + 1))
for i in range(1,rows):
    print("  " * i + "* " * (stars - 2*i))


rows = 5
num = ""
for i in range(1, rows + 1):
    num = num +" "+str(i)
    print(" " * (rows - i) + num)

# rows = 4

# for i in range(rows):
#     spaces = " " * (rows - i - 1)
#     stars = "*" * (2*i + 1)
#     print(spaces + stars)

# rows = 3
# stars = rows * 2 - 1

# for i in range(rows):
#     print("  " * (rows - i - 1) + "* " * (2*i + 1))

# for i in range(1, rows):
#     print("  " * i + "* " * (stars - 2*i))