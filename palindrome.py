N = int(input())
og_N = N
ans = 0
while N > 0:
    ans = ans * 10 + N % 10
    N = N // 10
if ans == og_N:
    print("Yes")
else:
    print("No")