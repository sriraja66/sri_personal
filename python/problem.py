# Given a character check if its a vowel or not using match case.

# Write a program has a single variable, age, which is a number. The function should print the price of a movie ticket based on the following rules:
# If the age is less than 5, the ticket is free (print "Free").
# If the age is between 5 and 12, the ticket price is $10 (print "10").
# If the age is between 13 and 64, the ticket price is $20 (print "20").
# If the age is 65 or older, the ticket price is $15 (print"15").

#   Create a program that has an integer monthNumber as a variable, where monthNumber ranges from 1 to 12. The function should return the name of the corresponding month (e.g., 1 for "January", 2 for "February", etc.). If the monthNumber is not between 1 and 12, return "Invalid month number". Use a match statement to implement this program.


txt= input("enter the character")
vowel=["a","e","i","o","u","A","E","I","O","U"]
match txt:
    
        case txt if txt in vowel:
         print("its a vowels ")
        case _:
          print("its not vowel")

 

age = int(input("enter the age "))
match age:
    case age if age<0:
        print("you enter the invalid number")
    case age if age<5:
        print("free")
    case age if age<=12:
        print("10")
    case age if age<=64:
        print("20")
    case _:
        print("15")


month=int(input("enter the month in number"))
match month:
    case 1 :
        print ("January")
    case 2 :
        print ("February")
    case 3:
        print ("March")
    case 4 :
        print ("April")
    case 5:
        print ("May")
    case 6:
        print ("June")
    case 7:
        print ("July")
    case 8:
        print ("August")
    case 9 :
        print("September")
    case 10 :
        print ("October")
    case 11:
        print ("November")
    case 12:
        print ("December")
    case _ :
        print ("enter the correct number")