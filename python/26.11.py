arr = [1,2,2,3]
arr_11 = arr
list22 = []
for i in range(len(arr)):
    temp_arr = arr.copy()  
    single = [temp_arr.pop(i)]
    list22 =single
    for k in temp_arr:
        list22.append(k)
        print(list22)



