a= int(input())
b= int(input())
a,b= min(a,b),max(a,b)
r=1
q=0
while(r!=0):
    r=a%b
    if r==0:
        q= a//b
    a=b
    b=r
print("GCD:",q)
