# 1.
# name1 = input("enter the text")
# word = name1.split("-")
# for i in word :
#     print(i)

# 1. loop method
# name2 =input("enter the text using the - ")

# word = ""       
# words = []       
# for char in name2:
#     if char != "-":   
#         word += char
#     else:
#         words.append(word)  
#         word = ""       
# if word:
#     words.append(word)

# for w in words:
#     print(w)


# 2.
# str1 = input("enter the text")
# reversed_str = str1[::-1]  
# print(reversed_str)

# 2. loop 
# str3 = input("enter the text") 
# reversed_str = ""

# for char in str1:
#     reversed_str = char + reversed_str  
# print(reversed_str)


# 3.
# text1 = input("enter the text ").lower()
# vowels = ["a","e","i","o","u"]
# count1 =0 
# for i in text1:
#     if i in vowels:
#         count1+=1
# print(count1)

# 4.
# text4 = input("enter the text").replace(" ","")
# print(text4)


# 5.
# password = input("Enter your password: ")

# special = "!@#$%^&*"
# count = 0

# for ch in password:
#     if ch in special:
#         count = count + 1

# if len(password) >= 8 and count > 0:
#     print("Password is strong")
# else:
#     print("Password is not strong")
