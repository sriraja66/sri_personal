
# year=int(input("enter the year"))
# if year % 4 ==0 and year != 0 :
#     print(year,"its a leap year")
# else:
#     print(year,"its a not leap year")

# user_password=input("enter the password")
# saved_password="SRI123"
# if user_password == saved_password:
#     print("your enter the correct password ")
# else :
#     print("your enter the incorrect password please enter the correct password ")
# Get a character from user and print if it is vowel or a consonant
# text=input("enter the text")
# vowel=["a","e","i","o","u","A","E","I","O","U"]
# if text in vowel :
#     print ("its is a vowel")
# else :
#     print ("it is a consonant")

num1=int(input("enter the first number"))
num2=int(input("enter the second number"))
num3=int(input("enter the third number"))
if num2 == num1 and num2 == num3 :
     print ("your enter the three same number") 
elif num1 == num2 or num1 == num3:
    print("you the enter the two same number")
elif num1>num2 and num1>num3  :
    print("first is the greater")
elif num2>num1 and num2>num3 :
    print ("second number is greater")
else :
    print ("third number is greater")
