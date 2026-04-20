year = int(input("enter the year"))
if year < 0 : 
    print("you enter the invalid year")
elif year%400 == 0 :
    print("Y")
elif year%4 ==0 and year%100 !=0:
    print("Y")
else:
    print("N")


a= int(input("enter the start number"))
b= int(input("enter the end number"))
sum=0
for i in range(a,b+1):
    if i%2==0:
     sum+=i
print(sum)

weight = int(input("enter the weight"))
if weight <=0:
    print("enter the weight more than a 1 kg")
elif weight<=5:
    print("The shipping cost is $",10*0.05+10)
elif weight <=20:
    print("The shipping cost is $",20*0.05+20,)
else :
    print("The shipping cost is $",50*0.05+50)


grade = int(input("enter the mark"))
if grade >100 or grade<0:
    print("your enter the invalid mark")
elif grade == 100:
    print("S")
elif grade>=90:
    print("A")
elif grade>=80:
    print("B")
elif grade >=70:
    print("C")
elif grade >=60:
    print("D")
elif grade >=50:
    print ("E")
else:
    print("F")


f = input("Enter the food (Pizza = P, Burger = B, Sandwich = S): ")
count = int(input("Enter the quantity: "))

if count <= 0:
    print("Invalid count")
else:
    if f == "P":
        total = count * 200
        print( (total * 0.05)+total)
    elif f == "B":
        total = count * 150
        print( (total * 0.05)+total)
    elif f == "S":
        total = count * 50
        print( (total * 0.05)+total)
    else:
        print("Invalid food")
  

num1 = int(input("enter the start number"))
num2 = int(input("enter the end number"))
sum=0