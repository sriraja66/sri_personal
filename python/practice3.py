# num=int(input("enter the number"))
# sum=0
# while num > 0:
#     digit = num % 10      
#     sum += digit          
#     num //= 10            
# print(sum)   


# num = int(input("enter the number"))
# sum=[]
# for i in range (1,num+1,1):
#      sum.append(i)
# print(sum)


# num1= int(input("enter the number"))
# sum =0
# for i in range (1,num1+1,1):
#     if i%7 == 0 and i%2 !=0:
#         sum = sum+i
# print(sum)

# def odd (n):
#  a =[]
#  for i in range (1,n+1):
#   if i%2 !=0:
#    a.append(i)
#  print(a)


# odd(987)


# def add_two (add):
#   mentors = ["a", "b", "c"]
#   mentors.append(add)
#   print(mentors)

# add_two("kjn")

# def sum_of_list(q):
#     total = 0
#     for i in q:
#         total = total + i
#     print (total)


# sum_of_list([987, 4, 6, 8, 7, 65, 6, 7, 7])


# odd =[1,3,4,5,6,7,8,9,7,5,3,5,6,7,]
# for i in odd:
#     if i%2 !=0:
#         print(odd[i])



# def sum(q):
#     total = 0
#     for i in q:
#         if i%3 == 0:
#          total = total + i
#     print (total)


# sum([3,4,67,4,9,])


# str1= "hello","world"
# print (str1[0][4])

# vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
# vowels_count = 0
# constant_count = 0
# str2 = input("enter the text").strip()

# for i in str2:
#     if i in vowels:
#         vowels_count += 1
#     else:
#         constant_count += 1

# print("Vowels count:", vowels_count)
# print("Constants count:", constant_count)


# str1 = "hello world"
# print(str1[4:2:-1])


# email = input("enter the email")
# print(email[-3:])


# email = "sriraja@gmail"
# print(email.split('@')) 
# def match (a,b):
#     for i in a:
#         if i==b:
#          print("found")
#          break
#     else:
#        print("not found")
        

# def even_odd(aa):
#     odd_count = 0
#     even_count = 0
#     if aa==[]:
#         print(-1)
#     else:
#         for i in aa:
#           if i % 2 == 0:
#             even_count = even_count + 1
#           else:
#              odd_count = odd_count + 1
#           print(even_count)
#           print(odd_count)
# even_odd([])




# def max (a):
#    large=0   
#    for i in a:
#         if large<i:
#             large =i
#    print(large)
#    a.remove(large)
#    large =0 
#    for i in a:
#        if large<i:
#            large =i
#    print(large)
# max([2,3,4,5,7,9])



# def neg_count (a):
#    nega_count =0
#    for i in a:
#       if i<0:
#          nega_count = nega_count+1
#    print(nega_count)     
# neg_count([-2,-3,-3,-3,8,9,2])


# def div_3 (a):
#     for i in a:
#         if i%3 ==0 :
#             print(i)
# div_3([3,6,9,6,4,5456,999,999,98989])
numbers = [2, 4, 6, 4, 8, 2, 9, 6]
unique = []      
duplicates = []  

for n in numbers:
    if n not in unique:      
        unique.append(n)
    elif n not in duplicates:  
        duplicates.append(n)
print("Duplicate numbers are:", duplicates)


def even_or_odd(num):
  num1 = int(input("Enter the number: "))
  if num1 % 2 ==0: 
      print("even")
  else:
    print("odd")
