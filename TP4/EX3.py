s = input()
res = ""
i = 0
while i < len(s):
    c = 1
    while i + c < len(s) and s[i + c] == s[i]:
        c += 1
    res += s[i] + str(c)
    i += c
print(res)