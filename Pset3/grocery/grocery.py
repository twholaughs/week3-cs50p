groclist={}

try:
    while True:
        
        uinput=input("").upper()
       
        if uinput in groclist:
               groclist[uinput]+=1
        else:
            groclist[uinput]=1

        
except EOFError:
    for key,value in groclist.items():
        print(f'{value} {key}')