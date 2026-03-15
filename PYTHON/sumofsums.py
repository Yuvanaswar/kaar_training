n = int(input())
lenn = len(str(n))
sum = 0
for i in range(1,lenn+1):
    #print(str(n)[i-1],i)
    sum+= int(str(n)[i-1])*i
    #print(sum)
print(sum)