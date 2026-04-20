# # thislist = ["apple", "banana", "cherry"]
# name ="sri raja"
# b=""
# a=""
# for i in name:
#     if i == " ":
#         a= a+ b
#         b=""
#     else:
#         b= b+i
# a=a+b
# print(a)
    
list11 = [1, 2, 3, 4, 5, 6, 7]
less_num = int(input("Enter the number: "))
less_num11 = -less_num
a = len(list11)
if less_num >= a:
    print("Invalid input")
else:
    for i in range(0, len(list11) + less_num11):
        print(list11[i])
