
# rows = 5
# num = ""
# rows_1 = rows-1 
# for i in range(1, rows + 1):
#     print(" " * (rows - i) +"* "*i)
# rows = 5
# stars = rows * 2 - 1
# steps =0
# for i in range(rows):
#     if steps == 0 or steps == rows:
#      print("  " * (rows - i - 1) + "* " * (2*i + 1))
#      steps+=1
#      print()
#     else:
#        star_11 = (" "*(rows - i-1)+"* "*(2*i + 1))
#        for k in range(1,len(star_11)-1):
#           if k == 1 or k == len(star_11)-1:
#              print("*",end="")
#           else:
#              print(" ")
          
#     steps+=1
# print(steps)

# rows = 5
# for i in range(rows):
   
#     spaces = rows - i - 1
#     stars = 2 * i + 1
#     if i == 0 or i == rows - 1:
#         print("  " * spaces + "*" * stars)
#     else:
#         print("  " * spaces + "*" + "  " * (stars - 2) + "*")

rows = 5

for i in range(rows):

    spaces = rows - i - 1
    stars = 2 * i + 1
    
    if i == 0 or i == rows - 1:
        print(" " * spaces + "*" * stars)
    else:
        print(" " * spaces + "*" + " " * (stars - 2) + "*")


# n = 5

# for i in range(n):
#     print(" " * (n-i-1), end="")
#     for j in range(2*i+1):
#         if j == 0 or j == 2*i or i == n-1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()