m = []
for a in range(1, 700):
    f = 1
    for x in range(1, 700):
        for y in range(1, 700):
            if ((y+3*x>a)or(x<20)or(y<50))==0:
                f = 0
    if f:
        m.append(a)
print(max(m))
        
        
