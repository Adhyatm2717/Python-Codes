# An Armstrong number is a number in which the sum of its digits each raised to the power of the number of digits equals the number itself.

N = int(input())
Num = N
ans = 0
og_N = N
count = 0

while N > 0:
    N = N // 10
    count+=1

for i in range (count):
    a = Num % 10
    ans += a**count
    Num = Num // 10

if og_N == ans:
    print("Yes", og_N, "is Armstrong number")
else:
    print("No")
