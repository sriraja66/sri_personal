
n = 9

for i in range(n):   
    for j in range(1, n - i + 1):  
        print(j,"",end="")
    print()
   


# nest_list = [["sri", 99],["aaagul", 99],["aagum",99],["shiva",55],["rama",90]]
# names=[]
# mark=0
# for i in nest_list:
#         if i[1]>mark:
#             mark = i[1]
# for k in nest_list:
#       if mark == k[1]:
#             names.append(k)

# result = names[0]           
# for m in names:
#             if m[0]<result[0]:
#                   result = m
# print(result)

# You are given a list of lists:
# list11 =[["sri", 80], ["ragul", 60], ["ram", 75]]
# list22 = list11[:]
# result1=[]
# for s in list22:
#     for i in list22:
#         for k in list22:
#             if i[1]>=k[1]:
#                 result=i
#         print(result)
#         result1.append(result)
#         list22.remove(result)
# print(result1)


# 1
# 2 3
# 4 5 6
# 7 8 9 10
# num = 1


# for row in range(1, 10):   
#     print(row) 
#     for col in range(row):
#         print(num, end=" ")
#         num += 1
#     print()


# string1 = "This is the table"
# search = "the"
# replace = "XYZ"

# result = ""
# i = 0

# while i < len(string1):
#     if string1[i:i+len(search)] == search:
#         result += replace
#         i += len(search)
#     else:
#         result += string1[i]
#         i += 1

# print(result)


def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a * b) // gcd(a, b)

def lcm_list(nums):
    result = nums[0]
    for n in nums[1:]:
        result = lcm(result, n)
    return result

numbers = [12, 18, 24]
print("LCM =", lcm_list(numbers))