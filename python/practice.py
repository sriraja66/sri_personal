num1=int(input("enter the number"))
match num1:
    case num1 if num1%3==0 and num1%5==0:
        print("yes",num1)
    case _:
        print("no")



# num2=int(input("enter the number"))
# a = num2%10
# b = num2//10
# match a,b:
#     case a,b if a>b:
#         print(a,"first number is big")
#     case a,b if b>a:
#         print(b,"second number is big")
#     case _:
#         print ("two number same")


# num3=int(input("enter the three digital number"))
# b=(num3//10)%10
# match b:
#     case b if b%2 ==0:
#         print("even")
#     case _:
#         print("odd")

# num4=int(input("enter the two digit number"))
# # num5 = int(input("enter the two digital number"))
# # a=num4%10
# # b=num5%10
# # match a,b:
# #     case a,b if a==b:
# #         print("yes")
# #     case _ :
# #         print("no")


