# nums = [2, 7, 11, 15]
# target = 26


# for num  in range(0,len(nums)):
#     if num == 0 :
#         continue
#     elif nums[num]+nums[num -1] == target:
#         print(num-1 , num)

# aa = "banana"
# bb= {}
# for i in aa :
#     if i not in bb :
#         bb[i] = 1
#     elif i in bb :
#         bb[i]+=1
# print(bb)


# Input_2= [0, 1, 0, 3, 12]
# last_1= len(Input_2)
# for i in Input_2:
#     if i == 0 :
#         Input_2.remove(i)
#         Input_2.append(i)
# print(Input_2)

# s = "rat"
# t = "car"

# t = list(t) 
# for i in s :
#     if i in t:
#         t.remove(i)

# if t == []:
#     print("true")
# else :
#     print("false")


# list_22 = []
# count_11 = 0
# def ragul(str_1, quer, search=0):

#     count = 0
#     if search == len(quer):
#         return list_22
#     # recusion 
#     if count_11 == len(str_1):
#         return
#     if str_1[count_11] == quer[search]:
#         count+=1
#     ragul(str_1,quer,count+1)

#     # for word in str_1:
#     #     if quer[search] == word:
#     #         count += 1
#     list_22.append(count)
#     return ragul(str_1, quer, search + 1)
# print(ragul(["aa","b"],["aa","b","c"]))


def count_match(str_1, quer, index=0):
    if index == len(str_1):
        return 0
    if str_1[index] == quer :
        count =1
    else:
        count =0
    return count + count_match(str_1, quer, index + 1)
def ragul(str_1, quer, search=0, result=None):
    if result is None:
        result = []
    if search == len(quer):
        return result
    count = count_match(str_1, quer[search])
    result.append(count)
    return ragul(str_1, quer, search + 1, result)
print(ragul(["aa","b"],["aa","b","c"]))

