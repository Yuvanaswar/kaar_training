a = int(input())
fact = 0
for i in range(2,int(a**0.5+1)):
    if a%i==0:
        fact+=1
if fact==0:
    print("Prime")
else:
    print("Not Prime")