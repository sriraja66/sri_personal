# arr = [2, 3, -8, 7, -1, 2, 3]
# largest_num=arr[0]
# for i in arr:
#     num = i
#     for k in arr:
#             num = num+k
#             if num > largest_num:
#                   largest_num = num
#     arr.remove(i)
    
# print(largest_num)
 
arr =[-5, -2, -7, -1, -3, -9, -4, -6, -8, -10]
current = 0
largest = arr[0]
for x in arr:
    current = current+x
    if current > largest:
        largest = current
    if current < 0:
        current = 0
print(largest)
# n=3
# min=0
# start = n-1
# for i in range(1,n+1):
#         min=n-i
#         print(" "*min,"* "*i)
# for k in range(start,0,-1):
#         max = n-k
#         print(" "*max,"* "*k)
    
def streak(a):
    count =0
    count_of_streak = 0
    count_list = []
    for i in a :
        if i > count :
            count_of_streak+=1
            count = i
        else:
            count=0
            count_list.append(count_of_streak)
    print(count_list)

streak([3, 4, 5, 2, 3, 4, 8, 1])


text = "sriraja"
first_letter = text[0]
name = text[-1]
for i in range (1,len(text)-1):
    name = name + text[i]
name = name + first_letter
print(name)

    