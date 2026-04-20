# list_1 = [1,5,2,3,7]
# key_1 = 2
# for i in list_1:
#     if i == key_1:
#         print("true")
#         break
# else:
#     print("false")



# list33 = [1,2,3,4,5,6,7,8,9]
# key = 1
# middle = 0
# start=list33[0]
# while True :
#     print(middle)
#     middle = middle+list33[-1]//2
#     if middle == key:
#         print("found",middle)
#         break
#     elif key > middle:
#         middle+=1
#     elif key < middle:
#         middle-=1


list33 = [1,2,3,4,5,6,7,8,9]
key = 8

start = 0
end = len(list33) - 1

while start <= end:
    middle = (start + end) // 2
    # print( middle)

    if list33[middle] == key:
        print( key, middle)
        break
    elif key > list33[middle]:
        start = middle + 1
    else:
        end = middle - 1
else:
    print("Not found")

n=4
final = 1
for i in range(n+1,0,-1):
    print(i)
    final = final*i
def fact (n):
    if n==1:
        return 1
    else:
        return n*fact(n-1)
fact(5)

n=5
start =0 
start_1 = 1
for i in range(0,n+1):
    print(start) 
    start=start_1
    start_1=start+start_1