#sum of prime digits in a given number
n = int(input())
sum = 0
while(n!=0):
    a= n%10
    if a==2 or a==3 or a==5 or a==7:
        sum+=a
    #print(a)
    n=n//10
  

print(sum)