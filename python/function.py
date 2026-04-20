# def add (a,b,c): return(a+b+c)
# add(3,4,5)

# def name (a):return("hello"+a)
# name("sri")

# def greet ():return("hello world")
# greet()

# def even (a):
#     if a%2 ==0:
#         return("even")
#     else:
#         return("odd")

# even(6)
# def leap (year):
#     if year < 0 : 
#       return("you enter the invalid year")
#     elif year%400 == 0 :
#       return("leap year")
#     elif year%4 ==0 and year%100 !=0:
#      return("leap year")
#     else:
#      return("Not a leap year")

# leap(2000)


# def max3 (a,b,c):
#     if a==b==c :
#         return(a)
#     elif a== b :
#         if a>c:
#             return(a)
#         else:
#             return(c)
#     elif b==c:
#         if b>a:
#             return(b)
#         else:
#             return(a)
#     elif a==c:
#         if a >b:
#             return(b)
#         else :
#              return(a)
#     elif a>b and a>c:
#         return(a)
#     elif b>a and b>c:
#         return(b)
#     elif c>a and c>b:
#         return (c)


# print(max3(3,3,5))
# print(max3(99,1,1))

# def fact (n):
#     if n == 0:
#         return(1)
#     elif n<0:
#         return("invalid input ")
#     else:
#         a=1
#         for i in range(1,n+1):
#             a=a*i
#             return(a)


# def calculator (a,operator,b):
#     if a == 0 or b== 0:
#         return("invalid input")
#     if operator == "+":
#         return(a+b)
#     elif operator == "-":
#         return(a-b)
#     elif operator == "*":
#         return(a*b)
#     elif operator == "/":
#         return(a/b)
#     elif operator == "//":
#         return(a//b)
#     elif operator == "%":
#         return(a%b)

# print(calculator(100,"/",233))

# def bmi_calculator(weight, height):
#     bmi = weight / (height ** 2)
#     if bmi < 18.5:
#         category = "Underweight"
#     elif 18.5 <= bmi < 25:
#         category = "Normal weight"
#     elif 25 <= bmi < 30:
#         category = "Overweight"
#     else:
#         category = "Obese"
#     return bmi, category

# print(bmi_calculator(70, 1.75))

# def celsius_to_fahrenheit(celsius):
#     fahrenheit = (celsius * 9/5) + 32
#     return celsius ,"to", fahrenheit
# print (celsius_to_fahrenheit(25))


# def calculate_bill(units):
#     if units <= 100:
#         bill = units * 5
#     elif units <= 200:
#         bill = (100 * 5) + ((units - 100) * 7)
#     else:
#         bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
#     return "the given units is ",units,"the amount for  is",bill
# print(calculate_bill(250))

# num=int(input("Enter the number:"))
# power=len(str(num))
# total=sum(int(i)**power for i in str(num))
# if total==num:
#     print("it is an armstrong number")
# else:
#     print("it is not armstrong number")

