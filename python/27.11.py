# start_num = int(input())
# end_num = int(input())

# for i in range(start_num, end_num + 1):
#     if i > 1:
#         for k in range(2, i):
#             if i % k == 0:
#                 break
#         else:
#             print(i)
n = 5

for i in range(1, n+1):
    left = ""
    right = ""
    for x in range(1, i+1):
        left += str(x)
    for x in range(i-1, 0, -1):
        right += str(x)

    ended = left + right
    print(ended)