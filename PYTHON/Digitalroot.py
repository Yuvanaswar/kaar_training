#sum of digits untill single digit

n = int(input())
print((n-1)%9 +1)

summ = 0
while(n!=0):
    summ+= n%10
    n=n//10
    if summ>9 and n==0:
        n=summ
        summ=0
print(summ)
