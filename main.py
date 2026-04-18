# 1-mashq
s = input()
print(s[::-1])
# 2-mashq
s = input()
print(s == s[::-1])
# 3-mashq
s = input()
print(len(s))
# 4-mashq
s = input().lower()
count = sum(1 for i in s if i in "aeiou")
print(count)
# 5-mashq
s = input()
print(len(s.split()))
