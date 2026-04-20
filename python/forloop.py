# a=int(input("enter the start number"))
# b=int(input("enter the stop number"))
# for num1 in range (a,b+1):
#     print (num1)

# a=input("enter the text")
# sum=""
# for txt in a:
#     sum=sum+txt
#     print(sum)

# a=input("enter the text")
# sum=len(a)
# for txt in range(0,sum,-1):
#     print(txt)

# for ok in range(55,76,+1):
#     print(ok)

# for welcome in range(0,7,+1):
#     print("welcome")

# i=int(input("enter the number"))
# sum=1

# for s in range(1,i+1):
#     sum = sum*s
#     print(s,"!is",sum)
    

# n=7
# for y in range (1,n):
#     if y%7==0:
#         print(y)

# sum=0
# for i in range (1,11+1):
#      if i%2 ==0:
#           sum=sum+1
# print(sum)

# a=3399039
# for i in str(a):
#     print(i)
# kilo = int(input("enter the kilometer"))
# if kilo <= 0:
#     print("invalid number")
# elif kilo <= 10 :
#     print (kilo*15)
# elif kilo <=20:
#     print(kilo*12)
# elif kilo >= 30:
#     print(kilo * 10)

# Write a function to find the water level in a tank after n minutes.
#  The tank fills by 7 liters each minute and leaks 3 liters.
#  The maximum capacity is 100 liters.
# def water_level(minutes):
#     # write your loop here
# water_level(1)
# water_level(10)
# water_level(30)
# steps = int(input("enter the step"))
# if steps <= 1000: 
#     print("rewards =",0)
# elif steps <5000:
#     print((steps//1000)*5)
# elif steps >= 5000:
#     print((steps//5000)*20)


month = int(input("enter the month"))
a= 100
b= 50
if month == 1:
    print (100)
elif month >1:
     print (month*50 + 50)