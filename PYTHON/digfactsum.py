n = int(input())
sum=0
while(n!=0):
    a = n%10
    fact=1
    for i in range(1,a+1):
        fact*=i
    sum+=fact
    n=n//10
print(sum)