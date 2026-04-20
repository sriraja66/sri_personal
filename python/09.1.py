# Given an array of Positive integers, count the number of prime numbers in it. Sample Input: {8, 14, 11, 23, 6}, Output: 2
# 2. The output prints the stars in an inverted pyramid pattern based on the number of rows.
# Sample Input 1:
# 3
# Sample Output 1:
# * * * * *
#  * * *
#    *


# n = 3

# for i in range(n):
#     spaces = i
#     stars = (n - i) * 2 - 1
#     print(" " * spaces + "* " * stars)


# nums = [8, 14, 11, 23, 6]
# numbers  = 0

# for n in nums:
#     if n > 1:
     
#         for i in range(2, n):
        
#             if n % i == 0:
#                 break
#         else:
#             numbers+=1
# print(numbers)



rows = 9

for i in range(1, rows + 1):
    if i == 1:
        print(" " * (rows - i) + "*")
    else:
        print(" " * (rows - i) + "*" + " " * (2*i - 3) + "*")

    


# string = "this is an island"
# substring = "is"
# string1=""
# # number of instances 3
# for i in string:
#     if i == " ":
#         for k in range(0,len(string1)):
#             if string1[k]== substring[0]:
#                 for m in range(str)

#     else:
#         string1+=i


# string_1="sri"
# for i in range(0,len(string_1)):
#     print(i)

n=5
space = 0
for i in range(n,0,-1):
    print(" "*space+str(i))
    space+=1