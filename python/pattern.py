# rows = 3

# for i in range(rows,0,-1):
#     if i == 1:
#         print(" " * (rows - i) + "*")
#     else:
#         print(" " * (rows - i) + "*" + " " * (2*i - 3) + "*")
# for i in range(2,rows+1):
#     print(" "*(rows-i)+"*"+" "*(2*i-3)+"*")








# n=5
# for i in range(1,n,+1):
#     if i == 1:
#         print(" "*(n-1)+"*")
#     else:
#         print(" "*(n-i)+"*"+" "*(2*i -3)+"*")

# for i in range(n,0,-1):
#     if i == 1 :
#         print(" "*(n-i)+"*")
#     else:
#         print(" "*(n-i)+"*"+" "*(2*i-3)+"*")
# k = 10 
# for i in range (1,k,+1):



# n= 3
# for i in range (n,0,-1):
#     if i == 1 :
#         print(" "*(n-i)+"*")
#     else:
#         print(" "*(n-i)+"*"+" "*(i*2-3)+"*")
# for k in range(0,n+1,+1):
#     print(" "*(n-k)+"*"+" "*(k*2-3)+"*")






# a=4
# n=5
# for i in range(1,a+1,+1):
#     if i == 1 :
#         print(" "*(a-i)+"*")
#     else:
#         print(" "*(a-i)+"*"+" "*(i*2-3)+"*")


# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))



# arr = [1, 2, 3]


# subarrays = []

# for i in range(len(arr)):
#     for j in range(i, len(arr)):
#         subarrays.append(arr[i:j+1])

# print(subarrays)

# arr = [1, 2, 3]

# subsequences = []

# for i in range(len(arr)):
#     subsequences.append([arr[i]])     # single element

# # non-continuous example
# subsequences.append([arr[0], arr[2]])

# print(subsequences)



n=5
for i in range (1,n+1,+1):
    if i == 1 or i == n:
        string_1 = str(i)+" "
        print(string_1*n+" ")
    else:
        string_1 = str(i)+" "
        string_2 = " "*(2*n - 3)    