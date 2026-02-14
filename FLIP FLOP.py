def palind(r):
    s=0
    e =len(r)-1
    while (s<e):
        if r[s]!=r[e]:
            return False
        
        s+=1
        e-=1
    return True

r=(1,2,3,4,4,3,2,5)

if palind(r):
    print("IT IS A FLIP FLOP")
else:
    print('IT IS NOT A FLIP FLOP')    

    