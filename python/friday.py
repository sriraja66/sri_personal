#1. Given 2 numbers N and M add both the numbers and check whether the sum is odd or even.
# Sample Testcase :
# INPUT
# 9 2
# OUTPUT
# odd



# N=int(input("enter the number"))
# M=int(input("enter the number"))
# A= (N+M)%2
# if A == 0:
#     print ("even")
# elif A < 0:
#    print("give the positive number")
# else:
#         print("odd")

# 2. You are given a 2 digit positive number ‘n’. You have to tell whether a number is great or
# not. A great number is a number whose sum of digits let (m) and product of digits let(j) when
# summed together gives the number back
# m+j=n


# num1=int(input("enter the 2 digit number"))
# first_num=num1//10
# second_num = num1%10
# A = (first_num+second_num)(first_num*second_num)
# if A<0 and num1<0:
#     print("enter the positive number ")
# elif A==num1:
#     print("greater")
# else :
#     print("no greater")


# 3. Electricity rates differ for residential and commercial consumers:
# Residential:
# ₹3.00 per unit (0–100)
# ₹5.00 per unit (101–200)
# ₹7.00 per unit (above 200)
# Commercial:
# ₹5.00 per unit (0–100)
# ₹7.00 per unit (101–200)
# ₹10.00 per unit (above 200)
# Write a program that takes consumer type and units consumed, then prints the bill.

# unit=int(input("enter the unit"))
# residential=input("enter the commercial , residential")
# if residential == "residential":
#  if unit <= 100 :
#   print("the bill is ",unit*3)
#  elif unit>=100 and unit<=200:
#   a=100*3
#   b=unit%100
#   print("your bill is",a+(b*5))
#  elif unit>200:
#   a=(100*3)(200*5)
#   b=unit%200
#   print("your bill is",a+(b*7))
# else:
#  if unit == "commercial":
#    unit <=100
#    print("your bill is ",unit*5)
#  elif unit <=200:
#   a=100*5
#   b=unit%200
#   print ("your bill is",a+(b*7))
#  elif unit > 200:
#      a=(100*3)(100*5)
#      b=unit%200
#      print("your bill is ",a+(b*10))



# kilo=int(input("enter the kilometer"))
# match kilo:
#     case kilo if kilo<=5:
#         if kilo <=4 and kilo >0:
#          print("your amount is ",50+kilo*10)
#         else:
#          print("your amount is ",kilo*10)
#     case kilo if kilo<15:
#         print ("your a amount is ",kilo*8)
#     case kilo if kilo  >=15:
#         print("your amount is ",kilo*6)


# a=int(input("enter the first side"))
# b=int(input("enter the second side"))
# c=int(input("enter the third side"))
# if a == b == c:
#     print("Equilateral ")
# elif a == b or b==c or a==c:
#     print("Isosceles")
# elif a!=b and b!=c and a!=c:
#     print("Scalene")
# else:
#     print("you enter the invalid side")



# num1 = int(input("enter the number"))
# match num1:
#     case num1:
#         if num1%3 == 0 and num1%5 == 0:
#             print("FizzBuzz")
#         elif num1%3 ==0:
#             print("Fizz")
#         elif num1%5 ==0:
#             print("buzz")
#         else:
#             print("invalid")



# stream=input("Enter your stream:(Science/Commerce/Arts)")
# match stream:
#   case'science':
#     sub=input("Enter your choice:(Medical/Engineering)")
#     match sub:
#       case 'Medical':
#         print("Science in your sub choice Medical")
#       case 'Engineering':
#         print("Science in your sub choice Engineering")
#       case _:
#         print("Invalid sub choice for Science")
#   case'Commerce':
#     sub=input("Enter your choice:(CA/B Com)")
#     match sub:
#       case 'CA':
#         print("commerce in your choice CA")
#       case 'B Com':
#         print("commerce in your choice B Com")
#       case _:
#         print("Invalid sub choice for commerce")
#   case 'Arts':
#     sub=input("Enter your choice:(History/Literature)")
#     match sub:
#        case 'History':
#          print("Arts in your choice is History" )
#        case 'Literature':
#          print("Arts in your choice is Literature")
#        case _:
#          print("Invalid sub choice in Arts")
#   case _:
#     print("Invalid stream")



#     time = int(input("Enter show time (in 24-hour format): "))
# if 9 <= time < 12:
#     print("Morning Show")
# elif 12 <= time < 16:
#     print("Matinee Show")
# elif 16 <= time < 20:
#     print("Evening Show")
# else:
#     print("Night Show")
# payment = input("Enter payment mode (UPI/Card/NetBanking/COD): ")
# match payment:
#     case "UPI":
#         print("You selected UPI payment")
#     case "Card":
#         print("You selected Debit/Credit Card payment")
#     case "NetBanking":
#         print("You selected Net Banking")
#     case "COD":
#         print("You selected Cash on Delivery")
#     case _:
#         print("Invalid Payment Mode")




# kilometers = float(input("Enter value in kilometers: "))
# choice = int(input(
#     "Choose conversion:\n"
#     "1 → Convert to meters\n"
#     "2 → Convert to centimeters\n"
#     "3 → Convert to millimeters\n"
#     "4 → Convert to miles\n"
#     "Enter your choice: "
# ))

# # Match-case for conversion
# match choice:
#     case 1:
#         result = kilometers * 1000
#         print(str(kilometers) + " km = " + str(result) + " meters")
#     case 2:
#         result = kilometers * 100000
#         print(str(kilometers) + " km = " + str(result) + " centimeters")
#     case 3:
#         result = kilometers * 1000000
#         print(str(kilometers) + " km = " + str(result) + " millimeters")
#     case 4:
#         result = kilometers * 0.621371
#         print(str(kilometers) + " km = " + str(result) + " miles")
#     case _:
#         print("Invalid Conversion")









    




















