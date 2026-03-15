n = int(input())
sq = n*n
summ=0
while(sq!=0):
    dig = sq%10

    summ+=dig
    
    sq=sq//10

if n==summ:
    print("Neon Number")
else:
    print("Normal")
