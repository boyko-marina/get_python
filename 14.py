abc22 = "0123456789abcdefghijkl"
abc15 = "0123456789abcde"
for x in abc15:
    a = "98"+x+"79641"
    b = "25"+x+"49"
    c = "63"+x+"5"
    r = int(a, 22)+int(b, 22)+int(c, 22)
    if r%21==0:
        print(r//21, int(x, 15))
    
