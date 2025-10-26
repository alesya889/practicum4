a=input()
a1=a.split(' ')
a2=[] #числа
for i in a1:
    a2.append(int(i))
for i in range(len(a2)-1):
    a2.remove(min(a2))
print(a2)