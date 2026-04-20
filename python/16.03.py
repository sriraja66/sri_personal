# nums = [2,7,11,15]
# target = 9
# for i in range (len(nums)):
#     if nums[i] + nums[i+1] == target :
#         print(i,i+1)
#         break

# a=["a","b"]
# b=["b","b"]
# if a == b :
#     print("true")
# else:
#     print("false")


input_1=["eat","tea","tan","ate","nat","bat"]
result = []
temp = []
for i in range (0,len(input_1)):
    for k in range (i+1,len(input_1)):
       o= list(input_1[i])
       temp.append()
       if o == k :
            temp.append(input_1[k])
            input_1.remove(input_1[k])
    result.append(temp)
    temp = []
print(result)

    
    