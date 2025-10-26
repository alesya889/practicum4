a=input()
a1=a.split(':')
if a1[0] == a1[1]:
    print('0')
elif a1[0]>a1[1]:
    print('1')
else:
    print('2')