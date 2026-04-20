# n = 3
# count_1 = 1

# for i in range(1, n+1):
#     print(" " * (n - i) + "#" * count_1)
#     count_1 += 2


# a="The  secret  mission"




# list1=["sri","raj"]
# result = ""
# for i in list1:
#     result = result+i+" "
# print(result[0:-1])


matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

rows = len(matrix)
cols = len(matrix[0])
result = []

for d in range(rows + cols - 1):
    print("d =", d)      # ← print d value

    temp = []

    # starting point of diagonal
    r = d if d < rows else rows - 1
    c = 0 if d < rows else d - (rows - 1)

    # collect diagonal values
    while r >= 0 and c < cols:
        temp.append(matrix[r][c])
        r -= 1
        c += 1

    # reverse for zig-zag pattern
    if d % 2 == 0:
        temp.reverse()

    result.extend(temp)

print("\nZig-Zag Output:")
print(*result)
