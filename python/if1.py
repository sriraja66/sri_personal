# temp=int(input("enter the temperature"))
# if temp <=10:
#     print("extremely cold")
# elif temp <=11 and temp >=20:
#     print("cold")
# elif temp <=21 and temp >=30 :
#     print("warm")
# elif temp <31 and temp >=40 :
#     print ("hot")
# else :
#     print ("extremely hot ")
# num1 = int(input("enter the number"))
# num2 = int(input("enter the number"))
# def add (a,b):
#  print(a+b)
# add(num1,num2)
# def power (a,b):
#     print(a**b)
# def traffic_signal (signal):
#     if signal == "red" or signal =="RED":
#         print("stop")
#     elif signal == "yellow" or signal == "YELLOW" :
#         print ("wait")
#     elif signal == "green" or signal == "GREEN":
#        print ("Goo")
#     else :
#         print ("enter the correct signal colour")
# signals=input("enter the traffic signal")
# traffic_signal(signals)



num1=int(input("enter the number"))
if num1<0:
    print("its is a negative number")
elif num1>0:
    print("its is a  positive")
else:
    print("its is a zero ")


text=input("enter the text")
vowel=["a","e","i","o","u","A","E","I","O","U"]
if text in vowel :
    print ("its is a vowel")
else :
    print ("it is a consonant")

total = float(input("enter the total amount"))
member = input("is the customer is member (yes/no)")
if member == "yes" or member == " yes" or member == " Yes":
    reward_point= int(total//10)
else :
    reward_point = 0
print ("the reward point is:",reward_point)
