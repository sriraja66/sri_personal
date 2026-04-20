# list_2 = [1,2,2,3,4,4,5]
# list_3 = []
# for i in list_2:
#     if i in list_3:
#         continue
#     else:
#         list_3.append(i)
# print(list_3)


# s1 = "ABCD"
# s2 = "CDAB"
# a=len(s1)//2
# if s2[-a:] == s1[:2]:
#     print("True")
# else:
#     print("false")


# aa="aabbcdeff"
# ab=[]
# for i in aa :
#     if i not in ab :
#         ab.append(i)
#     else:
#         ab.remove(i)
# print(ab[0])


# def second_largest(list99: list, abc=0):
#     a = list99[0]

#     for i in list99:
#         if i > a:
#             a = i

#     if abc == 1:
#         return a

#     list99.remove(a)

#     return second_largest(list99, abc + 1)
# print(second_largest([10, 5, 20, 8]))

# str_1="listen"
# str_2="silent"
# str_1 = list(str_1)
# str_2 = list(str_2)
# for  i in str_1:
#     if  i in str_2:
#         str_2.remove(i)
# if str_2 == []:
#     print("true")


# arr_1 = [1,5,7,1]
# sum_1 = 6
# count =0 
# for  i in range (0,len(arr_1)):
#     for k in range (i,len(arr_1)):
#         if arr_1[i]+arr_1[k] == sum_1:
#             count+=1
# print(count)

# arr_3=[[1,3],[2,6],[8,10],[15,18]]
# final_list = []
# temp = []
# temp.append (arr_3[0][0])
# count=0
# for  i in arr_3:
#    for k in i:
#       if k  > temp[count]:
#          temp.append(k)
#          count+=1
# for u in range (0,len(temp),2):
#    final_list.append(temp[u:u+2])
# print(final_list)

# arr = [1,2,3,4,5,6,7]
# k = 3
# arr_2 = []
# for  i in range (len(arr),0,-k):
#     print(arr[-1:i])


# str_1 = "superman"
# k = 3
# result  = ""
# for i in range (k,len(str_1),+1):
#     result += str_1[i]
# result  += str_1[0:k]
# print(result)


# a = str_1[k:]+str_1[:k]
# print(a)
# b= str_1[-k:]+str_1[:-k]
# print(b)

# nums = [-2,1,-3,4,-1,2,1,-5,4]
# for i in nums[1:]:
#     print(i)


# arr_3 = ["eat","tea","tan","ate","nat","bat"]

# # [["eat","tea","ate"],["tan","nat"],["bat"]]
# result =[]
# count=0
# for i  in  arr_3 :
#     result.append(i)
#     for k in arr_3[i:]:
#         a = result[count]
#         if len(a) == len(k):
#             for y in a :
#                 if 
def group_anagrams(words):
    d = {}

    for word in words:
        key = "".join(sorted(word))
        if key not in d:
            d[key] = []
        d[key].append(word)

    return list(d.values())

# print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
