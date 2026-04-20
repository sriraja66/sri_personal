n = 2

for i in range(n):
    if i == 0 or i == n - 1:
        print("* " * n)
    else:
        print("* " + "  " * (n - 2) + "*")


matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
]

for row in matrix:
    for value in row:
        print(value, end=" ")





s = "sri"
words = s.split()

vowels = "aeiouAEIOU"
max_vowel_count = 0

for word in words:
    count = 0
    for ch in word:
        if ch in vowels:
            count += 1
    
    if count > max_vowel_count:
        max_vowel_count = count

print(max_vowel_count)
