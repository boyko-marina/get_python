f=open("17.txt")
a = [int(x) for x in f]
maxi = -10**18
for i in range(len(a)):
    if abs(a[i])%100==17:
        maxi=max(maxi, a[i])
k = 0
for i in range(len(a)-2):
    if (int(100<=a[i]<=999)+int(100<=a[i+1]<=999)+int(100<=a[i+2]<=999))==1:
        if (a[i]+a[i+1]+a[i+2]<maxi):
            k+=1
print(k)
            
