# 1. Print the pattern for n = 3

# ```cmd
#     	   1
#          2 1
#       3 2 1
# ```

# n= 3
# space = n
# num = ""
# for i in range(1,n+1) :
#     i=str(i)
#     num = i+num
#     print(" "*space,num)
#     space-=1
    


a = "The quick brown fox jumped over the quick"
b = "quick"

full_letter = ""
full_sentence = ""
index_count = 0

for i in a:
    if i == " ":
        if full_letter == b:
            for k in range(len(full_sentence)):
                if full_sentence[k] == b[0]:
                    break
        full_letter = ""
    else:
        full_letter = full_letter + i

    full_sentence = full_sentence + i
    index_count += 1
if full_letter == b:
    for k in range(len(full_sentence)):
        if full_sentence[k] == b[0]:
            print(k)
            break
