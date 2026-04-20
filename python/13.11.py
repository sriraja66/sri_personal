Matrix_A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Matrix_B = [[9, 5, 7], [6, 5, 4], [3, 2, 1]]
matrix_c = []  

for i, j in zip(Matrix_A, Matrix_B):
    matrix_resultant = []  
    for S, R in zip(i, j):
        count_1 = S + R
        matrix_resultant.append(count_1)  
    matrix_c.append(matrix_resultant)  
print(matrix_c)

Matrix_A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Matrix_B = [[9, 5, 7], [6, 5, 4], [3, 2, 1]]
matrix_c = []  # final result

for i in range(len(Matrix_A)):              
    matrix_resultant = []                   
    for j in range(len(Matrix_A[0])):     
        count_1 = Matrix_A[i][j] + Matrix_B[i][j]
        matrix_resultant.append(count_1)
    matrix_c.append(matrix_resultant)
print(matrix_c)

# string = "This is incredible is not working"
# search_string = "is"
# text = ""
# count = 0

# for i in string:
#     if i == " ":
#         if text == search_string:
#             count += 1
#         text = ""  
#     else:
#         text += i
# if text == search_string:
#     count += 1

# print(count)
