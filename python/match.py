colour = input("enter the colour")
match colour:
    case "red" | "Red"|" red":
        print("stop")
    case "yellow" |" yellow" :
        print("wait")
    case _ :
        print("enter the correct colour")
num1= int(input("enter the number"))
match num1:
    case num if num%2==0:
        print("even number")
    case _:
        print("it is a odd number ")

num1=int(input("enter the first number"))
num2=int(input("enter the second number"))
symbol =input("enter the symbol")
match symbol:
      case "+":
            print(num1+num2)
      case "-":
            print(num1*num2)
      case "*":
            print(num1*num2)
      case "//":
            print(num1//num2)
      case "/":
            print(num1/num2)
day = int(input("enter the number"))
match day:
    case 1:
        print("sunday")
    case 2:
        print("monday")
    case 3:
        print("tuesday")
    case 4:
        print("wednesday")
    case 5:
        print ("thursday")
    case 6:
        print ("friday")
    case 7:
        print ("saturday")
    case _ :
        print ("enter the correct number below the 7 and above the 0 ")
shape = input("enter the shape ")
match shape:
   case "square":
      square_side=int(input("enter the side"))
      print (square_side*4)
   case "rectangular":
      rect1=int(input("enter the length "))
      rect2 =int(input("enter the breath"))
      print(rect1*rect2)
   case "circle":
      radius=int(input("enter the radius "))
      print(2*22/7**radius)
    
account_balance = int(input("enter the amount"))
if account_balance<=0:
    print("enter the amount above the 0")
action =input ("enter ")

