# whether given number is perfect or not?
# sum of factors (except given number ) == given number
a = int(input())
print("----")
sum=0
for i in range(1,a):
    if a%i==0:
        sum+=i
        print(i)
print("----")
if sum==a:
    print("Perfect")
else:
    print("Not Perfect")

    
