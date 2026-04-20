n=3
k=""
for i in range (1,n+1):
    for j in range (1,n+1):
        i=str(i)
        k = k+i
    print(k)
    k=""


def gcd(a,b):
    while b!=0:
        a,b = b,a%b
    return a


def find_gcd (arr):
    result = gcd (result,arr[i])
    return result
find_gcd([12,24,84])