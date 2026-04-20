# def find_avg (cities:list,temperature:list) -> str:
#     chennai_temp = 0
#     bangolore_temp = 0 
#     hyderabad_temp =0
#     chennai_count =0 
#     hyderabad_count =0
#     bangolore_count =0
#     for i in range(0,len(cities)):
#         if cities[i] == "chennai":
#             chennai_count+=1
#             chennai_temp = chennai_temp + temperature[i]
#         elif cities[i] == "hyderabad":
#             hyderabad_count+=1
#             hyderabad_temp = hyderabad_temp+temperature[i]
           
#         elif cities[i]== "bangolore":
#             bangolore_count +=1
#             bangolore_temp =bangolore_temp+temperature[i]
           
#     chennai_avg = chennai_temp/chennai_count
#     bangolore_avg = bangolore_temp/bangolore_count
#     hyderabad_avg = hyderabad_temp / hyderabad_count

#     if chennai_avg > bangolore_avg and chennai_avg > hyderabad_avg:
#             print("chennai")
#     elif bangolore_avg > chennai_avg and bangolore_avg > hyderabad_avg:
#             print("Hyderabad")
#     else:
#             print("Bangolore")

# find_avg(["chennai","bangolore","hyderabad","chennai","bangolore","hyderabad"],[30,40,23,49,40,50])

# def start_consonant (words:list) -> str :
#     vowels =["a","e","i","o","u"]
#     for i in words:
#         lower = i.lower()
#         if lower[0] not in vowels:
#             print(i)
# start_consonant(["apple","banana","orange","watermelon"])


# def check_missing_alphabet(text: str):
#     alphabet = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
#     contain_letter = ""
#     missing_letter = ""
#     text = text.lower()
    

#     for i in alphabet:
#         if i in text:
#             contain_letter = contain_letter + " " + i
#         else:
#             missing_letter = missing_letter + " " + i
        
#     if missing_letter == "":
#         print("True")
#     else:
#         print("False")
#         print("Missing letters:", missing_letter)
# check_missing_alphabet("The quick brown fox jumps over the lazy dog")


# def palindrome (a:str) -> str:
#     reversed_letter = ""
#     for i in a:
#         reversed_letter = i + reversed_letter
#     if a == reversed_letter :
#         print("palindrome")
#     else:
#         print(" not a palindrome")
# palindrome("madam")


def Balanced_Sentence (a:str):
    vowels =["a","e","i","o","u"]
    num = ["1","2","3","4","5","6","7","8","9","0"]
    a=a.lower()
    total_num =0
    vowels_count =0
    for i in a :
        if i in num:
            total_num+=1
        elif i in vowels:
            vowels_count+=1
    if total_num == vowels_count:
        print("True")
    else:
        print("False")


Balanced_Sentence("I have 3 apples and 2 oranges")