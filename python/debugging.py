# 1. There is an error while reversing the given string. Please identify and correct it.
# word = "Python"
# rev = ""
# for i in range(len(word)):
#     rev = word[i] + rev
# print("Reversed:", rev)


# 2. There is an error while counting vowels in the given text. Please identify and correct it.
# text = "Education"
# count = 0
# for ch in text:
#    if ch in "aeiouAEIOU":
#         count = count + 1
# print("Vowels:", count)

# 3. There is an error while finding the smallest element in the list. Please identify and correct it.
# nums = [1,2,9,5,3,8]
# min_num = nums[0]
# for i in range(0, len(nums)):
#     if  nums[i]< min_num:
#         min_num = nums[i]
# print(min_num)

# 4. There is an error while printing alternate elements from the list. Please identify and correct it.
# lst = [10, 20, 30, 40, 50]
# for i in range(0,len(lst),2):
#     print(lst[i])

# 5. There is an error while replacing negative numbers in the list with 0. Please identify and correct it.
# nums = [-3, 5, -2, 7]
# for i in range(len(nums)):
#     if nums[i] < 0:
#         nums[i] = 0
# print(nums)



# list1 = [5,6,8]
# list2 = [5,6]
# # if list1 == list2:
# #     print("same")
# # else :
# #     print ("not same ")


# list1 = [2, 3, 5, 8, 9, 10]
# even_sum = sum(i for i in list1 if i % 2 == 0)
# odd_sum = sum(i for i in list1 if i % 2 != 0)
# print("Sum of Even Numbers:", even_sum)
# print("Sum of Odd Numbers:", odd_sum)


# Count number of upper case and lower case in a string
# txt = "SriRAha JA osdhmaS"
# upper_case = sum(1 for i in txt if i.isupper())
# lower_case = sum(1 for i in txt if i.islower())
# print("Uppercase letters:", upper_case)
# print("Lowercase letters:", lower_case)